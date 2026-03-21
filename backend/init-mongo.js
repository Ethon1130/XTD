// MongoDB initialization script
db = db.getSiblingDB('xindatong');

// Create collections
db.createCollection('road_network');
db.createCollection('trajectory_data');
db.createCollection('users');
db.createCollection('navigation_history');
db.createCollection('traffic_data');

// Create indexes for better performance
db.road_network.createIndex({ "coordinates": "2dsphere" });
db.trajectory_data.createIndex({ "vehicle_id": 1, "created_at": -1 });
db.trajectory_data.createIndex({ "route": "2dsphere" });
db.navigation_history.createIndex({ "user_id": 1, "created_at": -1 });
db.traffic_data.createIndex({ "location": "2dsphere" });
db.traffic_data.createIndex({ "timestamp": -1 });

// Insert sample data
db.road_network.insertMany([
  {
    "coordinates": {
      "type": "LineString",
      "coordinates": [[116.3974, 39.9093], [116.4074, 39.9093]]
    },
    "road_type": "highway",
    "speed_limit": 80,
    "traffic_flow": 500,
    "road_name": "北京主干道",
    "updated_at": new Date()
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
    "updated_at": new Date()
  }
]);

db.traffic_data.insertMany([
  {
    "location": {
      "type": "Point",
      "coordinates": [116.3974, 39.9093]
    },
    "traffic_density": 0.7,
    "average_speed": 45,
    "timestamp": new Date(),
    "city": "北京"
  },
  {
    "location": {
      "type": "Point", 
      "coordinates": [104.0668, 30.5728]
    },
    "traffic_density": 0.5,
    "average_speed": 55,
    "timestamp": new Date(),
    "city": "成都"
  }
]);

print('MongoDB initialized successfully');
