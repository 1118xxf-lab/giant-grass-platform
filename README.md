# 巨菌草农业智慧云平台

基于无人机遥感数据的巨菌草生长监测与分析平台

## 技术栈

- **前端**: Vue.js 3 + TypeScript + ECharts + Mapbox GL
- **后端**: FastAPI + PostgreSQL + PostGIS
- **数据处理**: Python + GDAL + NumPy
- **时序数据**: InfluxDB
- **对象存储**: MinIO
- **部署**: Docker + Docker Compose

## 功能模块

- 影像数据管理与可视化
- 生理参数反演（LAI、叶绿素、生物量）
- 时空数据分析
- 生长状况评估与预警
- 自动报告生成

## 快速启动

```bash
docker-compose up -d
```

## 项目结构

```
giant-grass-platform/
├── frontend/          # Vue.js前端
├── backend/           # FastAPI后端
├── data-processor/    # 数据处理服务
├── nginx/             # Nginx配置
├── docs/              # 文档
└── docker-compose.yml # Docker编排
```
