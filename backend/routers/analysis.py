from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db, Image, ProcessingResult
from datetime import datetime
from typing import List, Optional

router = APIRouter()

@router.get("/growth-stage")
async def detect_growth_stage(
    image_id: int,
    db: Session = Depends(get_db)
):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="图片未找到")
    
    result = db.query(ProcessingResult).filter(ProcessingResult.image_id == image_id).first()
    
    if not result:
        raise HTTPException(status_code=404, detail="处理结果未找到")
    
    lai = result.lai_mean
    biomass = result.biomass_mean
    
    if lai < 1.5 and biomass < 20:
        stage = "苗期"
    elif lai < 2.5 and biomass < 40:
        stage = "分蘖期"
    elif lai < 4.0 and biomass < 70:
        stage = "拔节期"
    elif lai >= 4.0 and biomass >= 70:
        stage = "抽穗期"
    else:
        stage = "成熟期"
    
    return {
        "image_id": image_id,
        "growth_stage": stage,
        "lai": lai,
        "biomass": biomass
    }

@router.get("/anomaly-detection")
async def detect_anomalies(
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
    
    results = query.all()
    
    anomalies = []
    
    for image, result in results:
        if result.lai_mean < 1.0:
            anomalies.append({
                "image_id": image.id,
                "date": image.capture_date.isoformat(),
                "type": "low_lai",
                "value": result.lai_mean,
                "threshold": 1.0
            })
        
        if result.chlorophyll_mean < 20:
            anomalies.append({
                "image_id": image.id,
                "date": image.capture_date.isoformat(),
                "type": "low_chlorophyll",
                "value": result.chlorophyll_mean,
                "threshold": 20
            })
    
    return {"anomalies": anomalies, "count": len(anomalies)}

@router.get("/yield-prediction")
async def predict_yield(
    area_id: int,
    db: Session = Depends(get_db)
):
    results = db.query(ProcessingResult, Image).join(Image, ProcessingResult.image_id == Image.id).filter(Image.area_id == area_id).all()
    
    if not results:
        raise HTTPException(status_code=404, detail="暂无数据")
    
    latest_biomass = max(result.biomass_mean for result, _ in results)
    latest_lai = max(result.lai_mean for result, _ in results)
    
    predicted_yield = latest_biomass * 0.85 + latest_lai * 5
    
    return {
        "area_id": area_id,
        "predicted_yield": round(predicted_yield, 2),
        "latest_biomass": latest_biomass,
        "latest_lai": latest_lai
    }
