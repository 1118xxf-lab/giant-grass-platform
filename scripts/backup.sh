#!/bin/bash

set -e

echo "创建数据库备份..."

BACKUP_DIR="backups"
mkdir -p $BACKUP_DIR

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/grass_platform_$TIMESTAMP.sql"

docker-compose exec -T postgres pg_dump -U grass_user grass_platform > $BACKUP_FILE

if [ $? -eq 0 ]; then
    echo "备份成功: $BACKUP_FILE"
    
    # 保留最近7天的备份
    find $BACKUP_DIR -name "grass_platform_*.sql" -mtime +7 -delete
else
    echo "备份失败"
    exit 1
fi
