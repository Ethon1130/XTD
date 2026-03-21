按这个流程走，基本 10-20 分钟可完成一次完整演示。

**1. 准备配置（在 `D:\total_prac\dachuang` 执行）**
```bat
copy backend\.env.example backend\.env
copy ml_service\.env.example ml_service\.env
copy frontend\.env.example frontend\.env.local
```
然后编辑 `frontend\.env.local`，把 `VUE_APP_MAPBOX_TOKEN` 改成你自己的 Mapbox token。

**2. 启动后端/数据库/模型服务**
```bat
docker-compose -f docker-compose.dev.yml up -d mongodb backend ml_service
```

**3. 启动前端（新开一个终端）**
```bat
cd frontend
npm install
npm run serve
```

**4. 健康检查（新开一个终端）**
```bat
curl http://localhost:5000/api/health
curl http://localhost:5000/api/navigation/model-status
curl http://localhost:6000/api/health
```

**5. 打开页面演示**
1. 首页：`http://localhost:8080`
2. 导航页：`http://localhost:8080/navigation`
3. 管理后台：`http://localhost:8080/admin`

**6. 演示“AI路径计算”**
在导航页输入起点终点，点击“计算路径”，重点展示：
1. 距离/预计时间
2. 策略来源（AI模型）
3. 模型置信度

**7. 演示“降级可用性”（加分项）**
先停模型服务：
```bat
docker-compose -f docker-compose.dev.yml stop ml_service
```
再在导航页计算路径，展示：
1. 仍然能出路径
2. 策略来源变为“降级策略”
3. 有降级原因说明

恢复模型服务：
```bat
docker-compose -f docker-compose.dev.yml start ml_service
```

**8. 演示结束后（可选）**
```bat
docker-compose -f docker-compose.dev.yml down
```

如果你要，我可以再给你一份“答辩口播版（3分钟）演示话术”。