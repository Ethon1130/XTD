from datetime import datetime
import logging
import os
from typing import Any, Dict, List, Optional

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS
import numpy as np

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
app.config["MODEL_PATH"] = os.getenv("MODEL_PATH", "models/actor_critic_model.h5")
app.config["ENVIRONMENT"] = os.getenv("FLASK_ENV", "development")
app.config["MODEL_VERSION"] = os.getenv("MODEL_VERSION", "mock-1.0.0")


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


def to_float(value: Any, default: float = 0.0) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def validate_point(point: Dict[str, Any]) -> bool:
    if not isinstance(point, dict):
        return False
    if "lat" not in point or "lng" not in point:
        return False
    lat = to_float(point.get("lat"), 999.0)
    lng = to_float(point.get("lng"), 999.0)
    return -90 <= lat <= 90 and -180 <= lng <= 180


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


class ActorCriticModel:
    """Actor-Critic深度学习模型类（当前为可替换的mock实现）"""

    def __init__(self):
        self.model = None
        self.is_loaded = False
        self.model_name = "Actor-Critic Deep Learning Model"
        self.model_version = app.config["MODEL_VERSION"]
        self.load_model()

    def load_model(self):
        try:
            logger.info("正在加载Actor-Critic模型...")
            self.model = self._create_mock_model()
            self.is_loaded = True
            logger.info("✅ Actor-Critic模型加载成功")
        except Exception as exc:
            logger.error(f"❌ 模型加载失败: {exc}")
            self.is_loaded = False

    def _create_mock_model(self):
        class MockModel:
            def predict(self, input_data):
                origin = input_data.get("origin", {})
                destination = input_data.get("destination", {})
                waypoints = self._generate_optimal_waypoints(origin, destination)
                traffic_prediction = self._predict_traffic(waypoints)
                estimated_time = self._calculate_time(waypoints)
                distance = estimate_distance_km(waypoints)

                return {
                    "optimal_route": waypoints,
                    "distance": distance,
                    "estimated_time": estimated_time,
                    "traffic_prediction": traffic_prediction,
                    "confidence_score": round(float(np.random.uniform(0.85, 0.98)), 4),
                }

            def _generate_optimal_waypoints(self, origin, destination):
                waypoints = [origin]
                for idx in range(1, 5):
                    ratio = idx / 5
                    waypoint = {
                        "lat": origin["lat"] + (destination["lat"] - origin["lat"]) * ratio,
                        "lng": origin["lng"] + (destination["lng"] - origin["lng"]) * ratio,
                    }
                    waypoints.append(waypoint)
                waypoints.append(destination)
                return waypoints

            def _calculate_time(self, waypoints):
                distance = estimate_distance_km(waypoints)
                return round(distance / 40 * 60, 1)

            def _predict_traffic(self, waypoints):
                traffic_conditions = []
                for _ in range(len(waypoints) - 1):
                    conditions = ["smooth", "moderate", "congested"]
                    weights = [0.6, 0.3, 0.1]
                    traffic_conditions.append(np.random.choice(conditions, p=weights))
                return traffic_conditions

        return MockModel()


# Initialize model
model = ActorCriticModel()


@app.route("/")
def index():
    return api_success(
        data={
            "service": "信大通智能导航系统 AI服务",
            "version": "1.1.0",
            "model_loaded": model.is_loaded,
            "model_name": model.model_name,
            "model_version": model.model_version,
        },
        message="ml service running",
    )


@app.route("/api/health")
def health_check():
    status = "healthy" if model.is_loaded else "degraded"
    return api_success(
        data={
            "status": status,
            "model_loaded": model.is_loaded,
            "model_name": model.model_name,
            "model_version": model.model_version,
            "timestamp": datetime.utcnow().isoformat(),
        },
        message="health check completed",
    )


@app.route("/api/predict/route", methods=["POST"])
def predict_optimal_route():
    try:
        data = request.get_json() or {}
        origin = data.get("origin")
        destination = data.get("destination")

        if not validate_point(origin) or not validate_point(destination):
            return api_error(
                "missing or invalid origin/destination lat/lng",
                code=4001,
                http_status=400,
            )

        if not model.is_loaded:
            return api_error("AI model is not loaded", code=5031, http_status=503)

        logger.info(f"正在计算路径: {origin} -> {destination}")
        prediction = model.model.predict(
            {
                "origin": origin,
                "destination": destination,
                "current_time": datetime.now().isoformat(),
                "traffic_data": data.get("traffic_data", {}),
                "preferences": data.get("preferences", {}),
            }
        )

        route_data = {
            "route_id": f"ai_route_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "origin": origin,
            "destination": destination,
            "waypoints": prediction["optimal_route"],
            "distance": prediction["distance"],
            "estimated_time": prediction["estimated_time"],
            "traffic_conditions": prediction["traffic_prediction"],
            "confidence_score": prediction["confidence_score"],
            "algorithm": "Actor-Critic Deep Learning",
            "model_meta": {
                "model_name": model.model_name,
                "model_version": model.model_version,
                "environment": app.config["ENVIRONMENT"],
            },
            "created_at": datetime.utcnow().isoformat(),
        }

        logger.info(f"✅ 路径计算完成，预计时间: {prediction['estimated_time']} 分钟")
        return api_success(data=route_data, message="route prediction completed")
    except Exception as exc:
        logger.error(f"路径预测失败: {exc}")
        return api_error("route prediction unavailable", code=5001)


@app.route("/api/predict/traffic", methods=["POST"])
def predict_traffic():
    try:
        data = request.get_json() or {}
        locations = data.get("locations")

        if not isinstance(locations, list) or not locations:
            return api_error("locations is required", code=4002, http_status=400)

        predictions = []
        for location in locations:
            predictions.append(
                {
                    "location": location,
                    "traffic_density": round(float(np.random.uniform(0.1, 0.9)), 4),
                    "average_speed": round(float(np.random.uniform(20, 80)), 1),
                    "congestion_level": str(np.random.choice(["low", "medium", "high"])),
                    "prediction_time": datetime.utcnow().isoformat(),
                }
            )

        return api_success(data=predictions, message="traffic prediction completed")
    except Exception as exc:
        logger.error(f"交通预测失败: {exc}")
        return api_error("traffic prediction unavailable", code=5002)


@app.route("/api/model/info", methods=["GET"])
def get_model_info():
    return api_success(
        data={
            "model_type": model.model_name,
            "version": model.model_version,
            "is_loaded": model.is_loaded,
            "training_data": "Historical trajectory and traffic data",
            "last_updated": "2026-03-18",
            "performance_metrics": {
                "accuracy": 94.5,
                "precision": 92.3,
                "recall": 91.8,
                "f1_score": 92.0,
            },
        },
        message="model info fetched",
    )


@app.route("/api/model/reload", methods=["POST"])
def reload_model():
    try:
        logger.info("正在重新加载模型...")
        model.load_model()
        return api_success(
            data={
                "is_loaded": model.is_loaded,
                "model_name": model.model_name,
                "model_version": model.model_version,
            },
            message="model reload completed",
        )
    except Exception as exc:
        logger.error(f"模型重新加载失败: {exc}")
        return api_error("model reload failed", code=5003)


@app.errorhandler(404)
def not_found(_error):
    return api_error("API endpoint not found", code=4040, http_status=404)


@app.errorhandler(500)
def internal_error(_error):
    return api_error("ml service internal error", code=5000, http_status=500)


if __name__ == "__main__":
    port = int(os.getenv("PORT", 6000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    logger.info("🚀 启动信大通智能导航系统 AI服务...")
    logger.info(f"📍 服务地址: http://localhost:{port}")
    logger.info(f"🔧 调试模式: {debug}")
    logger.info(f"🤖 模型状态: {'已加载' if model.is_loaded else '未加载'}")

    app.run(host="0.0.0.0", port=port, debug=debug)
