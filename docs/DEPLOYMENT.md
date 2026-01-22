# 巨菌草农业智慧云平台 - 部署指南

## 生产环境部署

### 1. 环境配置

复制环境变量模板并修改：
```bash
cp .env.example .env
```

修改 `.env` 文件中的敏感信息：
- 数据库密码
- MinIO 访问密钥
- JWT 密钥
- InfluxDB Token

### 2. SSL 证书配置

使用 Let's Encrypt 获取 SSL 证书：
```bash
certbot certonly --standalone -d yourdomain.com
```

修改 `nginx/nginx.conf` 添加 HTTPS 配置

### 3. 数据库备份

创建备份脚本 `scripts/backup.sh`：
```bash
#!/bin/bash
docker-compose exec postgres pg_dump -U grass_user grass_platform > backup_$(date +%Y%m%d).sql
```

### 4. 监控和日志

- 使用 Prometheus + Grafana 监控系统性能
- 配置日志聚合（ELK 或 Loki）

### 5. 安全加固

- 限制数据库端口访问
- 配置防火墙规则
- 定期更新依赖包
- 启用 HTTPS

## 性能优化

- 配置 Redis 缓存
- 使用 CDN 加速静态资源
- 数据库索引优化
- 图片压缩和懒加载
