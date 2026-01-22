# API 文档

## 基础信息

- Base URL: `http://localhost/api`
- 认证方式: Bearer Token (可选)

## 端点列表

### 影像管理

#### 上传影像
```
POST /api/images/upload
Content-Type: multipart/form-data

参数:
- file: 影像文件
- capture_date: 拍摄日期 (YYYY-MM-DD)
- area_id: 区域ID (可选)
```

#### 获取影像列表
```
GET /api/images/list?skip=0&limit=100
```

#### 获取单张影像
```
GET /api/images/{image_id}
```

#### 删除影像
```
DELETE /api/images/{image_id}
```

### 指标查询

#### 获取时间序列
```
GET /api/metrics/timeseries?metric=lai&start_date=2024-05-01&end_date=2024-10-01&area_id=1

参数:
- metric: lai, chlorophyll, biomass
- start_date: 开始日期 (可选)
- end_date: 结束日期 (可选)
- area_id: 区域ID (可选)
```

#### 获取指标汇总
```
GET /api/metrics/summary?start_date=2024-05-01&end_date=2024-10-01&area_id=1
```

### 分析功能

#### 检测生长阶段
```
GET /api/analysis/growth-stage?image_id=1
```

#### 异常检测
```
GET /api/analysis/anomaly-detection?start_date=2024-05-01&end_date=2024-10-01&area_id=1
```

#### 产量预测
```
GET /api/analysis/yield-prediction?area_id=1
```

### 报告管理

#### 生成报告
```
POST /api/reports/generate

参数:
- start_date: 开始日期 (YYYY-MM-DD)
- end_date: 结束日期 (YYYY-MM-DD)
- area_id: 区域ID (可选)
- report_type: 报告类型 (growth, yield, anomaly)
```

#### 获取报告列表
```
GET /api/reports/list
```

## 数据模型

### Image
```json
{
  "id": 1,
  "filename": "image.tif",
  "capture_date": "2024-06-01T00:00:00",
  "upload_date": "2024-06-01T12:00:00",
  "area_id": 1,
  "minio_path": "uploads/image.tif"
}
```

### ProcessingResult
```json
{
  "id": 1,
  "image_id": 1,
  "lai_mean": 3.5,
  "lai_std": 0.8,
  "chlorophyll_mean": 42.0,
  "chlorophyll_std": 5.2,
  "biomass_mean": 75.0,
  "biomass_std": 12.3,
  "processing_date": "2024-06-01T12:30:00"
}
```

## 完整 API 文档

启动服务后访问: http://localhost/docs
