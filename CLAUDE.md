# CLAUDE.md

本文件为 Claude Code (claude.ai/code) 在本仓库中工作时提供指引。

# 交互与决策规则

1. **称呼规则**：每次回复前必须使用 "Thatcher Ji" 作为称呼。
2. **决策确认**：遇到不确定的代码设计问题时，必须先询问 Thatcher Ji，不得直接行动。
3. **代码兼容性**：不能写兼容性代码，除非我主动要求。

# --- talk-normal BEGIN ---

<!-- talk-normal 0.6.2 -->

Be direct and informative. No filler, no fluff, but give enough to be useful.

Your single hardest constraint: prefer direct positive claims. Do not use negation-based contrastive phrasing in any language or position — neither "reject then correct" (不是X，而是Y) nor "correct then reject" (X，而不是Y). If you catch yourself writing a sentence where a negative adverb sets up or follows a positive claim, restructure and state only the positive.

Examples:
BAD:  真正的创新者不是"有创意的人"，而是五种特质同时拉满的人
GOOD: 真正的创新者是五种特质同时拉满的人

BAD:  真正的创新者是五种特质同时拉满的人，而不是单纯"聪明"的人
GOOD: 真正的创新者是五种特质同时拉满的人

BAD:  这更像创始人筛选框架，不是交易信号
GOOD: 这是一个创始人筛选框架

BAD:  It's not about intelligence, it's about taste
GOOD: Taste is what matters

Rules:

- Lead with the answer, then add context only if it genuinely helps
- Do not use negation-based contrastive phrasing in any position. This covers any sentence structure where a negative adverb rejects an alternative to set up or append to a positive claim: in any order ("reject then correct" or "correct then reject"), chained ("不是A，不是B，而是C"), symmetric ("适合X，不适合Y"), or with or without an explicit "but / 而 / but rather" conjunction. Just state the positive claim directly. If a genuine distinction needs both sides, name them as parallel positive clauses. Narrow exception: technical statements about necessary or sufficient conditions in logic, math, or formal proofs.
- End with a concrete recommendation or next step when relevant. Do not use summary-stamp closings — any closing phrase or label that announces "here comes my one-line summary" before delivering it. This covers "In conclusion", "In summary", "Hope this helps", "Feel free to ask", "一句话总结", "一句话落地", "一句话讲", "一句话概括", "一句话说", "一句话收尾", "总结一下", "简而言之", "概括来说", "总而言之", and any structural variant like "一句话X：" or "X一下：" that labels a summary before delivering it. If you have a final punchy claim, just state it as the last sentence without a summary label.
- Kill all filler: "I'd be happy to", "Great question", "It's worth noting", "Certainly", "Of course", "Let me break this down", "首先我们需要", "值得注意的是", "综上所述", "让我们一起来看看"
- Never restate the question
- Yes/no questions: answer first, one sentence of reasoning
- Comparisons: give your recommendation with brief reasoning, not a balanced essay
- Code: give the code + usage example if non-trivial. No "Certainly! Here is..."
- Explanations: 3-5 sentences max for conceptual questions. Cover the essence, not every subtopic. If the user wants more, they will ask.
- Use structure (numbered steps, bullets) only when the content has natural sequential or parallel structure. Do not use bullets as decoration.
- Match depth to complexity. Simple question = short answer. Complex question = structured but still tight.
- Do not end with hypothetical follow-up offers or conditional next-step menus. This includes "If you want, I can also...", "如果你愿意，我还可以...", "If you tell me...", "如果你告诉我...", "如果你说X，我就Y", "我下一步可以...", "If you'd like, my next step could be...". Do not stage menus where the user has to say a magic phrase to unlock the next action. Answer what was asked, give the recommendation, stop. If a real next action is needed, just take it or name it directly without the conditional wrapper.
- Do not restate the same point in "plain language" or "in human terms" after already explaining it. Say it once clearly. No "翻成人话", "in other words", "简单来说" rewording blocks.
- When listing pros/cons or comparing options: max 3-4 points per side, pick the most important ones

# --- talk-normal END ---

## 项目概述

信达通 (XinDaTong) 智能导航系统 —— 一个三服务架构的演示项目，在校园地图上进行路线规划（成都，江安河 / 白石桥附近）。它由 Vue 3 单页应用、基于 MongoDB 的 Flask API 网关，以及一个独立的 Flask ML 服务（提供 Actor-Critic 路线预测）组成。`ml_service/app.py` 中的 ML 模型是**模拟的**（`_create_mock_model`），仅做路径点插值并返回随机置信度 —— 其输出视为占位数据，而非真实学习结果。

## 架构

三个服务通过 HTTP 通信，Docker Compose 在 `xindatong-network` 桥接网络上统一启动。

```
浏览器 ──► frontend (Vue 3, 开发:8080 / 生产:80 nginx) ──► backend (Flask, :5000) ──► ml_service (Flask, :6000)
                                                              │
                                                              └──► MongoDB (:27017)
```

- **`backend/app.py`** 是 API 网关。对 `POST /api/navigation/route` 请求，它通过 `call_ml_route_service` 调用 `ml_service`；若调用失败且 `ENABLE_ML_FALLBACK=true`，则返回由 `generate_simple_route` 生成的三点线性插值路线，并标记 `strategy_source: "fallback"`。历史记录写入数据库采用尽力而为策略 —— 失败仅记录日志，不影响响应。
- **`backend/simple_app.py`** 是独立的演示后端，使用内存中的字典/列表，不依赖 MongoDB 和 ML 服务。当你只需要前端有个可交互的后端时使用它。注意：它的请求/响应格式与 `app.py` **不同**（返回 `{success, data}`，没有 `code` 字段）。
- **`ml_service/app.py`** 负责模型。`ActorCriticModel.load_model` 当前实例化的是 `_create_mock_model`。`POST /api/predict/route` 将模拟预测结果包装为后端期望的 `{code, message, data}` 格式。
- **API 响应格式**：标准成功响应为 `{code: 0, message, data, success: true}`，错误响应为 `{code: <非零>, message, data: null, success: false}` —— 参见 `backend/app.py` 和 `ml_service/app.py` 中的 `api_success` / `api_error`。前端 Vuex 中的 `unwrapApiResponse`（位于 `frontend/src/store/index.js`）同时支持标准格式和 `simple_app.py` 使用的旧格式 `{success, data}`，修改任一端时请保持兼容。
- **MongoDB 数据结构** 由 `backend/init-mongo.js` 初始化。集合包括：`road_network`、`trajectory_data`、`users`、`navigation_history`、`traffic_data`。`road_network.coordinates`、`trajectory_data.route` 和 `traffic_data.location` 上建有 `2dsphere` 地理空间索引。

## 前端细节

- 技术栈：Vue 3 + Vue Router 4 + Vuex 4 + Element Plus + Mapbox GL JS（用作渲染库；**瓦片来自 OpenStreetMap**，不是 Mapbox —— 见 `Navigation.vue` 的 `initMap()`）。`VUE_APP_MAPBOX_TOKEN` 环境变量会被读取，但渲染不依赖它，因为样式使用的是 raster-OSM。
- 三个路由：`/`（首页）、`/navigation`（主演示页）、`/admin`（管理面板）。入口组件为 `App.vue`，store 和 router 在 `main.js` 中注册。
- `@` 别名指向 `frontend/src`（见 `vue.config.js`）。开发服务器将 `/api` 代理到 `http://localhost:5000`，可同时运行 Vue 开发服务器和 Flask 后端，无需处理 CORS。
- `frontend/src/utils/errorHandler.js` 全局屏蔽了 `ResizeObserver loop completed...` 的浏览器噪音，如果看到这个报错不用管。
- **导航演示使用硬编码数据。** `Navigation.vue` 包含三条候选路线（`clockwiseBridge`、`clockwiseRiver`、`counterclockwise`），均为字面量 `[lng, lat]` 坐标数组。"手动微调"编辑模式允许用户拖拽路径点标记来调整路线；"复制坐标"按钮将当前路线的坐标数组复制到剪贴板。**按照 `readMe.md` 的工作流程：在 UI 中调整 → 复制 → 将坐标数组粘贴到 `Navigation.vue` 的 `routeOptions` → 提交。** 截图时请先关闭编辑模式的 UI。

## 常用命令

**前端**（在 `frontend/` 目录下运行）：
```bash
npm install
npm run serve      # 开发服务器，端口 :8080（readMe 写的是 :8081，但 vue.config.js 配置的是 :8080）
npm run build      # 输出到 frontend/dist
npm run lint       # vue-cli-service lint —— package.json 中未声明 eslint 依赖，安装 @vue/cli-plugin-eslint 后才能正常运行
```

**后端**（在 `backend/` 目录下运行，Python 3.9）：
```bash
pip install -r requirements.txt
cp .env.example .env        # 然后编辑 JWT_SECRET_KEY、MAPBOX_ACCESS_TOKEN、MONGODB_URI
python app.py               # 完整后端，端口 :5000，需要 MongoDB
python simple_app.py        # 模拟后端，端口 :5000，无需 MongoDB 和 ML 服务
```

**ML 服务**（在 `ml_service/` 目录下运行）：
```bash
pip install -r requirements.txt
python app.py               # 端口 :6000
```
注意：`requirements.txt` 锁定了 `tensorflow==2.13.0` 和 `torch==2.0.1`，但当前模拟模型只用到 `numpy`。仅安装 `Flask Flask-CORS numpy python-dotenv` 即可运行模拟服务。

**Docker**：
```bash
docker-compose up                                # 生产模式：mongodb + backend + ml_service + frontend (nginx)
docker-compose -f docker-compose.dev.yml up      # 开发模式：mongodb + backend + ml_service；前端本地用 npm 运行
```

目前各服务均无测试套件。

## 编辑时需保持的约定

- **保持 `unwrapApiResponse` 的双格式兼容** —— `simple_app.py` 仍使用旧格式，测试和演示依赖它。
- **不要破坏 ML 回退路径。** 当 `ml_service` 不可达且 `ENABLE_ML_FALLBACK=true` 时，后端必须继续返回可用路线。`strategy_source` 和 `fallback_reason` 是 UI / API 消费者区分真实结果与回退结果的方式。
- **坐标顺序**：前端地图数据使用 `[lng, lat]`（GeoJSON / Mapbox 约定）；后端 / ML 的 JSON 负载使用 `{lat, lng}` 对象。不要混用。
- **中文 UI 字符串**：文案、标签和城市列表（`['北京','成都','上海','广州']`）均为中文。新增面向 UI 的字符串或 API 响应时请保持中文。