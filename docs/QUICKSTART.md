# 快速启动指南

## 前置要求

- Docker 和 Docker Compose
- Python 3.8+ (本地开发)
- Node.js 18+ (本地开发)

## 使用 Docker Compose 启动

1. 克隆项目并进入目录
```bash
cd giant-grass-platform
```

2. 启动所有服务
```bash
docker-compose up -d
```

3. 访问应用
- 前端: http://localhost
- 后端API: http://localhost/api
- API文档: http://localhost/docs
- MinIO: http://localhost:9001
- InfluxDB: http://localhost:8086

## 本地开发

### 后端开发
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 前端开发
```bash
cd frontend
npm install
npm run dev
```

### 数据处理
```bash
cd data-processor
pip install -r requirements.txt
python test_processor.py
```

## 数据库初始化

```bash
docker-compose exec backend python -c "
from database import engine, Base
Base.metadata.create_all(bind=engine)
print('数据库表创建成功')
"
```

## 常用操作

查看日志
```bash
docker-compose logs -f [service_name]
```

停止服务
```bash
docker-compose down
```

重启服务
```bash
docker-compose restart [service_name]
```
