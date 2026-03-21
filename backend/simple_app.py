from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from datetime import datetime
import random

app = Flask(__name__)
CORS(app)

# 模拟数据存储
road_network_data = [
    {
        "coordinates": {
            "type": "LineString",
            "coordinates": [[116.3974, 39.9093], [116.4074, 39.9093]]
        },
        "road_type": "highway",
        "speed_limit": 80,
        "traffic_flow": 500,
        "road_name": "北京主干道",
        "updated_at": datetime.now().isoformat()
    },
    {
        "coordinates": {
            "type": "LineString", 
            "coordinates": [[116.4074, 39.9093], [116.4174, 39.9093]]
        },
        "road_type": "arterial",
        "speed_limit": 60,
        "traffic_flow": 300,
        "road_name": "成都路",
        "updated_at": datetime.now().isoformat()
    }
]

traffic_data = [
    {
        "location": {
            "type": "Point",
            "coordinates": [116.3974, 39.9093]
        },
        "traffic_density": 0.7,
        "average_speed": 45,
        "timestamp": datetime.now().isoformat(),
        "city": "北京"
    },
    {
        "location": {
            "type": "Point", 
            "coordinates": [104.0668, 30.5728]
        },
        "traffic_density": 0.5,
        "average_speed": 55,
        "timestamp": datetime.now().isoformat(),
        "city": "成都"
    }
]

navigation_history = []

@app.route('/')
def index():
    return jsonify({
        'message': '信大通智能导航系统 API',
        'version': '1.0.0',
        'status': 'running'
    })

@app.route('/api/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'database': 'simulated',
        'timestamp': datetime.utcnow().isoformat()
    })

@app.route('/api/map/road-network', methods=['GET'])
def get_road_network():
    city = request.args.get('city')
    road_type = request.args.get('road_type')
    
    filtered_data = road_network_data
    if city:
        filtered_data = [r for r in filtered_data if city in r.get('road_name', '')]
    if road_type:
        filtered_data = [r for r in filtered_data if r['road_type'] == road_type]
    
    return jsonify({
        'success': True,
        'data': filtered_data,
        'count': len(filtered_data)
    })

@app.route('/api/map/traffic-realtime', methods=['GET'])
def get_realtime_traffic():
    city = request.args.get('city')
    limit = int(request.args.get('limit', 100))
    
    filtered_data = traffic_data
    if city:
        filtered_data = [t for t in filtered_data if t['city'] == city]
    
    return jsonify({
        'success': True,
        'data': filtered_data[:limit],
        'count': len(filtered_data[:limit])
    })

@app.route('/api/navigation/route', methods=['POST'])
def calculate_route():
    data = request.get_json()
    
    if not data or 'origin' not in data or 'destination' not in data:
        return jsonify({
            'success': False,
            'error': 'Origin and destination are required'
        }), 400
    
    origin = data['origin']
    destination = data['destination']
    
    # 生成简单路径
    route_data = {
        'route_id': f"route_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        'origin': origin,
        'destination': destination,
        'waypoints': [
            origin,
            {'lat': (origin['lat'] + destination['lat']) / 2, 
             'lng': (origin['lng'] + destination['lng']) / 2},
            destination
        ],
        'distance': round(random.uniform(5, 20), 1),
        'estimated_time': round(random.uniform(15, 45), 1),
        'traffic_conditions': random.choice(['smooth', 'moderate', 'congested']),
        'created_at': datetime.utcnow().isoformat()
    }
    
    # 保存到历史记录
    navigation_history.insert(0, route_data)
    if len(navigation_history) > 50:  # 只保留最近50条记录
        navigation_history.pop()
    
    return jsonify({
        'success': True,
        'data': route_data
    })

@app.route('/api/navigation/history', methods=['GET'])
def get_navigation_history():
    limit = int(request.args.get('limit', 50))
    
    return jsonify({
        'success': True,
        'data': navigation_history[:limit],
        'count': len(navigation_history[:limit])
    })

@app.route('/api/admin/dashboard', methods=['GET'])
def get_dashboard_data():
    stats = {
        'total_roads': len(road_network_data),
        'total_traffic_points': len(traffic_data),
        'total_trajectories': 1250,
        'total_navigations': len(navigation_history),
        'cities': ['北京', '成都', '上海', '广州'],
        'tasks': {
            'completed': random.randint(150, 200),
            'pending': random.randint(20, 40),
            'in_progress': random.randint(5, 15)
        },
        'availability': {
            '北京': random.randint(85, 95),
            '成都': random.randint(80, 90),
            '上海': random.randint(90, 98),
            '广州': random.randint(85, 92)
        },
        'traffic_volume': {
            '北京': random.randint(1000, 1500),
            '成都': random.randint(800, 1200),
            '上海': random.randint(1200, 1800),
            '广州': random.randint(900, 1400)
        }
    }
    
    return jsonify({
        'success': True,
        'data': stats
    })

@app.route('/api/admin/statistics', methods=['GET'])
def get_statistics():
    statistics = {
        'traffic_trends': [
            {'date': '2024-01-01', 'volume': random.randint(1000, 1400)},
            {'date': '2024-01-02', 'volume': random.randint(1200, 1600)},
            {'date': '2024-01-03', 'volume': random.randint(1100, 1500)}
        ],
        'route_efficiency': {
            'average_time': round(random.uniform(20, 30), 1),
            'average_distance': round(random.uniform(10, 15), 1),
            'success_rate': round(random.uniform(90, 98), 1)
        },
        'user_activity': {
            'active_users': random.randint(1000, 2000),
            'daily_requests': random.randint(3000, 5000),
            'peak_hours': ['08:00', '18:00']
        }
    }
    
    return jsonify({
        'success': True,
        'data': statistics
    })

if __name__ == '__main__':
    print("🚀 启动信大通智能导航系统后端服务...")
    print("📍 服务地址: http://localhost:5000")
    print("🔧 使用模拟数据模式")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
