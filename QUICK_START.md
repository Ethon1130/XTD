# 快速启动指南

## 系统要求

- Docker Desktop
- Node.js 18+ (如果本地开发)
- Python 3.9+ (如果本地开发)

## 启动方式

### 方式一：使用Docker (推荐)

1. **启动后端服务**
```bash
docker-compose -f docker-compose.dev.yml up -d mongodb backend ml_service
```

2. **启动前端服务**
```bash
cd frontend
npm install
npm run serve
```

3. **访问应用**
- 前端：http://localhost:8080
- 后端API：http://localhost:5000
- AI服务：http://localhost:6000

### 方式二：本地开发

1. **启动MongoDB**
```bash
docker run -d --name mongodb -p 27017:27017 -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=password mongo:latest
```

2. **启动后端**
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
python app.py
```

3. **启动AI服务**
```bash
cd ml_service
pip install -r requirements.txt
cp .env.example .env
python app.py
```

4. **启动前端**
```bash
cd frontend
npm install
npm run serve
```

## 配置说明

### 后端环境变量 (.env)
```
FLASK_ENV=development
FLASK_DEBUG=True
MONGODB_URI=mongodb://admin:password@localhost:27017/xindatong?authSource=admin
ML_SERVICE_URL=http://localhost:6000
JWT_SECRET_KEY=your-secret-key-here
MAPBOX_ACCESS_TOKEN=your-mapbox-token-here
```

### 前端环境变量
创建 `frontend/.env.local`：
```
VUE_APP_API_BASE_URL=http://localhost:5000/api
```

## 功能测试

### 1. 测试后端API
```bash
# 健康检查
curl http://localhost:5000/api/health

# 获取道路网络数据
curl http://localhost:5000/api/map/road-network

# 获取仪表板数据
curl http://localhost:5000/api/admin/dashboard
```

### 2. 测试AI服务
```bash
# 健康检查
curl http://localhost:6000/api/health

# 路径预测
curl -X POST http://localhost:6000/api/predict/route \
  -H "Content-Type: application/json" \
  -d '{
    "origin": {"lat": 39.9093, "lng": 116.3974},
    "destination": {"lat": 39.9193, "lng": 116.4074}
  }'
```

## 页面功能

### 首页 (/)
- 系统介绍
- 核心特性展示
- 实时数据统计

### 智能导航 (/navigation)
- 路径规划
- 实时地图显示
- 导航历史记录

### 管理后台 (/admin)
- 仪表板数据
- 统计图表
- 用户管理
- 系统设置

## 故障排除

### 1. MongoDB连接失败
- 检查MongoDB容器是否运行
- 验证连接字符串和认证信息

### 2. AI服务不可用
- 检查ML服务容器状态
- 查看服务日志：`docker logs xindatong-ml-service-dev`

### 3. 前端无法访问后端
- 检查CORS配置
- 验证API基础URL设置

### 4. 地图不显示
- 配置Mapbox Access Token
- 检查网络连接

## 开发说明

### 项目结构
```
xindatong-navigation/
├── frontend/          # Vue.js前端
├── backend/           # Flask后端
├── ml_service/        # AI模型服务
├── docker-compose.yml # 生产环境
├── docker-compose.dev.yml # 开发环境
└── README.md
```

### API文档
详细的API文档请参考：
- 后端API：http://localhost:5000
- AI服务API：http://localhost:6000

### 部署
生产环境部署请使用：
```bash
docker-compose up -d
```
