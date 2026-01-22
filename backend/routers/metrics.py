from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db, Image, ProcessingResult
from datetime import datetime, timedelta
from typing import List, Optional

router = APIRouter()

@router.get("/timeseries")
async def get_time_series(
    metric: str = Query(..., description="指标: lai, chlorophyll, biomass"),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    area_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Image, ProcessingResult).join(ProcessingResult, Image.id == ProcessingResult.image_id)
    
    if area_id:
        query = query.filter(Image.area_id == area_id)
    
    if start_date:
        query = query.filter(Image.capture_date >= datetime.strptime(start_date, "%Y-%m-%d"))
    
    if end_date:
        query = query.filter(Image.capture_date <= datetime.strptime(end_date, "%Y-%m-%d"))
    
    results = query.order_by(Image.capture_date).all()
    
    data = []
    for image, result in results:
        value_map = {
            "lai": result.lai_mean,
            "chlorophyll": result.chlorophyll_mean,
            "biomass": result.biomass_mean
        }
        
        data.append({
            "date": image.capture_date.isoformat(),
            "value": value_map.get(metric, 0),
            "std": getattr(result, f"{metric}_std", 0)
        })
    
    return data

@router.get("/summary")
async def get_metrics_summary(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    area_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(ProcessingResult, Image).join(Image, ProcessingResult.image_id == Image.id)
    
    if area_id:
        query = query.filter(Image.area_id == area_id)
    
    if start_date:
        query = query.filter(Image.capture_date >= datetime.strptime(start_date, "%Y-%m-%d"))
    
    if end_date:
        query = query.filter(Image.capture_date <= datetime.strptime(end_date, "%Y-%m-%d"))
    
    results = query.all()
    
    if not results:
        return {"message": "暂无数据"}
    
    summary = {
        "lai": {
            "mean": sum(r[0].lai_mean for r in results) / len(results),
            "max": max(r[0].lai_mean for r in results),
            "min": min(r[0].lai_mean for r in results)
        },
        "chlorophyll": {
            "mean": sum(r[0].chlorophyll_mean for r in results) / len(results),
            "max": max(r[0].chlorophyll_mean for r in results),
            "min": min(r[0].chlorophyll_mean for r in results)
        },
        "biomass": {
            "mean": sum(r[0].biomass_mean for r in results) / len(results),
            "max": max(r[0].biomass_mean for r in results),
            "min": min(r[0].biomass_mean for r in results)
        },
        "count": len(results)
    }
    
    return summary
