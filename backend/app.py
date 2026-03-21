from datetime import datetime
import os
from typing import Any, Dict, List, Optional, Tuple

from bson.objectid import ObjectId
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from pymongo import MongoClient
import requests

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "default-secret-key")
app.config["MONGODB_URI"] = os.getenv(
    "MONGODB_URI", "mongodb://localhost:27017/xindatong"
)
app.config["ML_SERVICE_URL"] = os.getenv("ML_SERVICE_URL", "http://localhost:6000")
app.config["ML_REQUEST_TIMEOUT"] = float(os.getenv("ML_REQUEST_TIMEOUT", "8"))
app.config["ENABLE_ML_FALLBACK"] = (
    os.getenv("ENABLE_ML_FALLBACK", "true").lower() == "true"
)

# Initialize extensions
CORS(app)
jwt = JWTManager(app)

# MongoDB connection
try:
    client = MongoClient(app.config["MONGODB_URI"], serverSelectionTimeoutMS=3000)
    db = client.xindatong
    client.admin.command("ping")
    print("✅ MongoDB connected successfully")
except Exception as exc:
    print(f"❌ MongoDB connection failed: {exc}")
    db = None


def api_success(
    data: Any = None, message: str = "ok", code: int = 0, http_status: int = 200, **extra: Any
):
    payload = {"code": code, "message": message, "data": data, "success": True}
    payload.update(extra)
    return jsonify(payload), http_status


def api_error(
    message: str, code: int = 5000, http_status: int = 500, data: Optional[Any] = None, **extra: Any
):
    payload = {"code": code, "message": message, "data": data, "success": False}
    payload.update(extra)
    return jsonify(payload), http_status


def serialize_doc(doc: Dict[str, Any]) -> Dict[str, Any]:
    if doc and "_id" in doc:
        doc["_id"] = str(doc["_id"])
    return doc


def get_collection(collection_name: str):
    if db is None:
        raise RuntimeError("Database not connected")
    return db[collection_name]


def validate_point(point: Dict[str, Any]) -> bool:
    if not isinstance(point, dict):
        return False
    if "lat" not in point or "lng" not in point:
        return False
    try:
        lat = float(point["lat"])
        lng = float(point["lng"])
    except (TypeError, ValueError):
        return False
    return -90 <= lat <= 90 and -180 <= lng <= 180


def to_float(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def estimate_distance_km(waypoints: List[Dict[str, Any]]) -> float:
    if len(waypoints) < 2:
        return 0.0
    total = 0.0
    for idx in range(len(waypoints) - 1):
        lat1 = to_float(waypoints[idx].get("lat"))
        lng1 = to_float(waypoints[idx].get("lng"))
        lat2 = to_float(waypoints[idx + 1].get("lat"))
        lng2 = to_float(waypoints[idx + 1].get("lng"))
        total += ((lat2 - lat1) ** 2 + (lng2 - lng1) ** 2) ** 0.5 * 111
    return round(total, 2)


def summarize_traffic(traffic_conditions: Any) -> str:
    if isinstance(traffic_conditions, str):
        return traffic_conditions
    if not isinstance(traffic_conditions, list) or not traffic_conditions:
        return "moderate"

    score_map = {"smooth": 1, "low": 1, "moderate": 2, "medium": 2, "congested": 3, "high": 3}
    numeric = [score_map.get(str(item).lower(), 2) for item in traffic_conditions]
    avg = sum(numeric) / len(numeric)
    if avg < 1.5:
        return "smooth"
    if avg < 2.5:
        return "moderate"
    return "congested"


def generate_simple_route(
    origin: Dict[str, Any], destination: Dict[str, Any], reason: Optional[str] = None
) -> Dict[str, Any]:
    midpoint = {
        "lat": (to_float(origin["lat"]) + to_float(destination["lat"])) / 2,
        "lng": (to_float(origin["lng"]) + to_float(destination["lng"])) / 2,
    }
    waypoints = [origin, midpoint, destination]
    distance = estimate_distance_km(waypoints)
    estimated_time = round((distance / 35) * 60, 1) if distance > 0 else 0
    return {
        "route_id": str(ObjectId()),
        "origin": origin,
        "destination": destination,
        "waypoints": waypoints,
        "distance": distance,
        "estimated_time": estimated_time,
        "traffic_conditions": "moderate",
        "strategy_source": "fallback",
        "algorithm": "fallback-linear-interpolation",
        "model_confidence": None,
        "fallback_reason": reason,
        "created_at": datetime.utcnow().isoformat(),
    }


def parse_ml_payload(ml_payload: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(ml_payload, dict):
        raise ValueError("ML response payload is invalid")

    if ml_payload.get("code") == 0 or ml_payload.get("success") is True:
        data = ml_payload.get("data")
        if isinstance(data, dict):
            return data
    raise ValueError(ml_payload.get("message") or ml_payload.get("error") or "ML response failed")


def call_ml_route_service(
    origin: Dict[str, Any],
    destination: Dict[str, Any],
    traffic_data: Optional[Dict[str, Any]],
    preferences: Optional[Dict[str, Any]],
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    response = requests.post(
        f"{app.config['ML_SERVICE_URL']}/api/predict/route",
        json={
            "origin": origin,
            "destination": destination,
            "traffic_data": traffic_data or {},
            "preferences": preferences or {},
        },
        timeout=app.config["ML_REQUEST_TIMEOUT"],
    )
    response.raise_for_status()

    raw_payload = response.json()
    route_data = parse_ml_payload(raw_payload)
    waypoints = route_data.get("waypoints") or route_data.get("optimal_route") or [origin, destination]
    distance = to_float(route_data.get("distance"), estimate_distance_km(waypoints))

    normalized = {
        "route_id": route_data.get("route_id") or str(ObjectId()),
        "origin": route_data.get("origin") or origin,
        "destination": route_data.get("destination") or destination,
        "waypoints": waypoints,
        "distance": distance,
        "estimated_time": to_float(route_data.get("estimated_time"), 0.0),
        "traffic_conditions": summarize_traffic(route_data.get("traffic_conditions")),
        "strategy_source": "ai_model",
        "algorithm": route_data.get("algorithm", "Actor-Critic Deep Learning"),
        "model_confidence": route_data.get("confidence_score"),
        "model_meta": route_data.get("model_meta", {}),
        "created_at": route_data.get("created_at") or datetime.utcnow().isoformat(),
    }
    return normalized, raw_payload


def get_ml_service_status() -> Dict[str, Any]:
    try:
        response = requests.get(
            f"{app.config['ML_SERVICE_URL']}/api/health",
            timeout=app.config["ML_REQUEST_TIMEOUT"],
        )
        if response.status_code != 200:
            return {
                "reachable": False,
                "status": "down",
                "reason": f"HTTP {response.status_code}",
            }

        payload = response.json()
        healthy = payload.get("code") == 0 or payload.get("success") is True
        data = payload.get("data", {}) if isinstance(payload, dict) else {}
        return {
            "reachable": healthy,
            "status": "healthy" if healthy else "degraded",
            "model_loaded": data.get("model_loaded"),
            "model_version": data.get("model_version"),
            "message": payload.get("message"),
        }
    except requests.RequestException as exc:
        return {"reachable": False, "status": "down", "reason": str(exc)}


@app.route("/")
def index():
    return api_success(
        data={
            "service": "信大通智能导航系统 API",
            "version": "1.1.0",
            "ml_service_url": app.config["ML_SERVICE_URL"],
        },
        message="backend service running",
    )


@app.route("/api/health")
def health_check():
    db_status = "disconnected"
    try:
        if db:
            db.command("ping")
            db_status = "connected"
    except Exception:
        db_status = "disconnected"

    ml_status = get_ml_service_status()
    status = "healthy" if db_status == "connected" else "degraded"

    return api_success(
        data={
            "status": status,
            "database": db_status,
            "ml_service": ml_status,
            "timestamp": datetime.utcnow().isoformat(),
        },
        message="health check completed",
    )


@app.route("/api/navigation/model-status", methods=["GET"])
def navigation_model_status():
    ml_status = get_ml_service_status()
    return api_success(
        data={
            "ml_service_url": app.config["ML_SERVICE_URL"],
            "ml_service": ml_status,
            "fallback_enabled": app.config["ENABLE_ML_FALLBACK"],
        },
        message="model status fetched",
    )


@app.route("/api/map/road-network", methods=["GET"])
def get_road_network():
    try:
        collection = get_collection("road_network")
        city = request.args.get("city")
        road_type = request.args.get("road_type")

        query = {}
        if city:
            query["city"] = city
        if road_type:
            query["road_type"] = road_type

        roads = list(collection.find(query))
        return api_success(
            data={"items": [serialize_doc(road) for road in roads], "count": len(roads)},
            message="road network fetched",
        )
    except Exception as exc:
        return api_error(str(exc), code=5001)


@app.route("/api/map/traffic-realtime", methods=["GET"])
def get_realtime_traffic():
    try:
        collection = get_collection("traffic_data")
        city = request.args.get("city")
        limit = int(request.args.get("limit", 100))

        query = {}
        if city:
            query["city"] = city

        traffic_data = list(collection.find(query).sort("timestamp", -1).limit(limit))
        return api_success(
            data={"items": [serialize_doc(item) for item in traffic_data], "count": len(traffic_data)},
            message="traffic data fetched",
        )
    except Exception as exc:
        return api_error(str(exc), code=5002)


@app.route("/api/navigation/route", methods=["POST"])
def calculate_route():
    try:
        data = request.get_json() or {}
        origin = data.get("origin")
        destination = data.get("destination")
        traffic_data = data.get("traffic_data", {})
        preferences = data.get("preferences", {})

        if not validate_point(origin) or not validate_point(destination):
            return api_error(
                "origin/destination is required and must contain valid lat/lng",
                code=4001,
                http_status=400,
            )

        prefer_ai = bool(data.get("use_ai", True))
        route_data = None
        source_payload = None
        fallback_reason = None

        if prefer_ai:
            try:
                route_data, source_payload = call_ml_route_service(
                    origin=origin,
                    destination=destination,
                    traffic_data=traffic_data,
                    preferences=preferences,
                )
            except Exception as exc:
                fallback_reason = str(exc)
                if not app.config["ENABLE_ML_FALLBACK"]:
                    return api_error(
                        message=f"ML route calculation failed: {fallback_reason}",
                        code=5021,
                        http_status=502,
                    )
                route_data = generate_simple_route(origin, destination, reason=fallback_reason)
        else:
            route_data = generate_simple_route(origin, destination, reason="use_ai=false")

        if route_data["strategy_source"] == "fallback":
            route_data["fallback_reason"] = route_data.get("fallback_reason") or fallback_reason

        # Save history when DB is ready, but do not block route response if DB fails.
        try:
            if db:
                collection = get_collection("navigation_history")
                collection.insert_one(route_data)
        except Exception as exc:
            print(f"⚠️ navigation history save failed: {exc}")

        extra = {}
        if source_payload and isinstance(source_payload, dict):
            extra["ml_message"] = source_payload.get("message")

        return api_success(data=serialize_doc(route_data), message="route calculated", **extra)
    except Exception as exc:
        return api_error(str(exc), code=5003)


@app.route("/api/navigation/history", methods=["GET"])
def get_navigation_history():
    try:
        collection = get_collection("navigation_history")
        user_id = request.args.get("user_id")
        limit = int(request.args.get("limit", 50))

        query = {}
        if user_id:
            query["user_id"] = user_id

        history = list(collection.find(query).sort("created_at", -1).limit(limit))
        return api_success(
            data={"items": [serialize_doc(item) for item in history], "count": len(history)},
            message="navigation history fetched",
        )
    except Exception as exc:
        return api_error(str(exc), code=5004)


@app.route("/api/admin/dashboard", methods=["GET"])
def get_dashboard_data():
    try:
        road_collection = get_collection("road_network")
        traffic_collection = get_collection("traffic_data")
        trajectory_collection = get_collection("trajectory_data")
        nav_collection = get_collection("navigation_history")

        stats = {
            "total_roads": road_collection.count_documents({}),
            "total_traffic_points": traffic_collection.count_documents({}),
            "total_trajectories": trajectory_collection.count_documents({}),
            "total_navigations": nav_collection.count_documents({}),
            "cities": ["北京", "成都", "上海", "广州"],
            "tasks": {"completed": 156, "pending": 23, "in_progress": 8},
            "availability": {"北京": 92, "成都": 88, "上海": 95, "广州": 90},
            "traffic_volume": {"北京": 1250, "成都": 980, "上海": 1450, "广州": 1100},
        }

        return api_success(data=stats, message="dashboard data fetched")
    except Exception as exc:
        return api_error(str(exc), code=5005)


@app.route("/api/admin/statistics", methods=["GET"])
def get_statistics():
    try:
        city = request.args.get("city")
        start_date = request.args.get("start_date")
        end_date = request.args.get("end_date")

        statistics = {
            "query": {"city": city, "start_date": start_date, "end_date": end_date},
            "traffic_trends": [
                {"date": "2024-01-01", "volume": 1200},
                {"date": "2024-01-02", "volume": 1350},
                {"date": "2024-01-03", "volume": 1100},
            ],
            "route_efficiency": {
                "average_time": 25.5,
                "average_distance": 12.3,
                "success_rate": 94.2,
            },
            "user_activity": {
                "active_users": 1250,
                "daily_requests": 3400,
                "peak_hours": ["08:00", "18:00"],
            },
        }
        return api_success(data=statistics, message="statistics fetched")
    except Exception as exc:
        return api_error(str(exc), code=5006)


@app.errorhandler(404)
def not_found(_error):
    return api_error("Endpoint not found", code=4040, http_status=404)


@app.errorhandler(500)
def internal_error(_error):
    return api_error("Internal server error", code=5000, http_status=500)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "True").lower() == "true"

    print("🚀 启动信大通智能导航系统后端服务...")
    print(f"📍 服务地址: http://localhost:{port}")
    print(f"🔧 调试模式: {debug}")
    print(f"🤖 模型服务: {app.config['ML_SERVICE_URL']}")

    app.run(host="0.0.0.0", port=port, debug=debug)
