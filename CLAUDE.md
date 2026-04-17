# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

信大通 (XinDaTong) Intelligent Navigation System — a three-service demo that plans routes over a campus map (Chengdu, near 江安河 / 白石桥). It combines a Vue 3 SPA, a Flask API gateway backed by MongoDB, and a separate Flask ML service that exposes an Actor-Critic route predictor. The ML model shipped in `ml_service/app.py` is a **mock** (`_create_mock_model`) that interpolates waypoints and returns random confidence scores — treat its outputs as stubs, not learned behavior.

## Architecture

Three services communicate over HTTP. Compose brings them up together on the `xindatong-network` bridge.

```
Browser ──► frontend (Vue 3, :8080 dev / :80 nginx) ──► backend (Flask, :5000) ──► ml_service (Flask, :6000)
                                                            │
                                                            └──► MongoDB (:27017)
```

- **`backend/app.py`** is the API gateway. For `POST /api/navigation/route` it calls `ml_service` via `call_ml_route_service`; if the call fails and `ENABLE_ML_FALLBACK=true`, it returns a linearly interpolated three-point route produced by `generate_simple_route` and tags `strategy_source: "fallback"`. The DB write for history is best-effort — failures are logged but don't break the response.
- **`backend/simple_app.py`** is a standalone demo backend using in-memory dicts/lists, no MongoDB, no ML service. Use it when you just want the frontend to have something to talk to. It does **not** share request/response shape conventions with `app.py` (it returns `{success, data}` without the `code` field).
- **`ml_service/app.py`** owns the model. `ActorCriticModel.load_model` currently instantiates `_create_mock_model`. `POST /api/predict/route` wraps the mock prediction into the `{code, message, data}` envelope the backend expects.
- **API envelope**: The canonical response shape is `{code: 0, message, data, success: true}` for success and `{code: <nonzero>, message, data: null, success: false}` for errors — see `api_success` / `api_error` in both `backend/app.py` and `ml_service/app.py`. The Vuex `unwrapApiResponse` in `frontend/src/store/index.js` supports both this shape and the legacy `{success, data}` shape (used by `simple_app.py`), so keep that compatibility if you touch either side.
- **MongoDB schema** is seeded by `backend/init-mongo.js`. Collections: `road_network`, `trajectory_data`, `users`, `navigation_history`, `traffic_data`. Geospatial `2dsphere` indexes exist on `road_network.coordinates`, `trajectory_data.route`, and `traffic_data.location`.

## Frontend specifics

- Vue 3 + Vue Router 4 + Vuex 4 + Element Plus + Mapbox GL JS (used as the rendering lib; **tiles come from OpenStreetMap**, not Mapbox — see `Navigation.vue` `initMap()`). The `VUE_APP_MAPBOX_TOKEN` env var is read but not required for rendering because the style is raster-OSM.
- Three routes: `/` (Home), `/navigation` (the main demo), `/admin` (dashboard). Entry component is `App.vue`; store and router wired in `main.js`.
- `@` aliases `frontend/src` (see `vue.config.js`). Dev server proxies `/api` → `http://localhost:5000` so you can run the Vue dev server and the Flask backend side by side without CORS friction.
- `frontend/src/utils/errorHandler.js` swallows `ResizeObserver loop completed...` browser noise globally; don't treat that as a real error if it surfaces.
- **Navigation demo is hardcoded.** `Navigation.vue` contains three candidate routes (`clockwiseBridge`, `clockwiseRiver`, `counterclockwise`) with literal `[lng, lat]` coordinate arrays. The "手动微调" edit mode lets the user drag waypoint markers to reshape a route; the "复制坐标" button copies the current route's coordinate array to the clipboard. **Per `readMe.md`, the workflow for fixing a route is: adjust in the UI → copy → paste the array into `Navigation.vue`'s `routeOptions` → commit.** When taking screenshots, strip the edit-mode UI first.

## Commands

**Frontend** (run from `frontend/`):
```bash
npm install
npm run serve      # dev server on :8080 (readMe references :8081 but vue.config.js is :8080)
npm run build      # output to frontend/dist
npm run lint       # vue-cli-service lint — no eslint deps are declared in package.json, so this will fail until you install @vue/cli-plugin-eslint
```

**Backend** (run from `backend/`, Python 3.9):
```bash
pip install -r requirements.txt
cp .env.example .env        # then edit JWT_SECRET_KEY, MAPBOX_ACCESS_TOKEN, MONGODB_URI
python app.py               # full backend on :5000, requires MongoDB
python simple_app.py        # mock backend on :5000, no MongoDB, no ML service
```

**ML service** (run from `ml_service/`):
```bash
pip install -r requirements.txt
python app.py               # :6000
```
Note: `requirements.txt` pins `tensorflow==2.13.0` and `torch==2.0.1` but the current mock model uses only `numpy`. You can install just `Flask Flask-CORS numpy python-dotenv` to run the mock.

**Docker**:
```bash
docker-compose up                                # prod-style: mongodb + backend + ml_service + frontend (nginx)
docker-compose -f docker-compose.dev.yml up      # dev: mongodb + backend + ml_service only; run frontend locally via npm
```

No test suite exists in any service.

## Conventions to preserve when editing

- **Keep the dual response-shape tolerance in `unwrapApiResponse`** — `simple_app.py` still returns the legacy shape, and tests/demos depend on it.
- **Don't break the ML fallback path.** The backend must continue to return a usable route when `ml_service` is unreachable, as long as `ENABLE_ML_FALLBACK=true`. `strategy_source` and `fallback_reason` are how the UI/API consumer distinguishes real vs fallback results.
- **Coordinate order**: the frontend map data uses `[lng, lat]` (GeoJSON / Mapbox convention); the backend/ML JSON payloads use `{lat, lng}` objects. Don't mix them.
- **Chinese UI strings**: copy, labels, and city lists (`['北京','成都','上海','广州']`) are Chinese. Preserve the language when adding strings to views or API responses that flow to the UI.
