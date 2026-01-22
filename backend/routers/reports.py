from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, Image, ProcessingResult
from datetime import datetime
from typing import Optional

router = APIRouter()

@router.post("/generate")
async def generate_report(
    start_date: str,
    end_date: str,
    area_id: Optional[int] = None,
    report_type: str = "growth",
    db: Session = Depends(get_db)
):
    query = db.query(Image, ProcessingResult).join(ProcessingResult, Image.id == ProcessingResult.image_id)
    
    if area_id:
        query = query.filter(Image.area_id == area_id)
    
    query = query.filter(
        Image.capture_date >= datetime.strptime(start_date, "%Y-%m-%d"),
        Image.capture_date <= datetime.strptime(end_date, "%Y-%m-%d")
    )
    
    results = query.order_by(Image.capture_date).all()
    
    if not results:
        raise HTTPException(status_code=404, detail="暂无数据")
    
    report_data = {
        "report_id": f"RPT_{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "start_date": start_date,
        "end_date": end_date,
        "area_id": area_id,
        "type": report_type,
        "generated_at": datetime.now().isoformat(),
        "data": []
    }
    
    for image, result in results:
        report_data["data"].append({
            "date": image.capture_date.isoformat(),
            "lai": result.lai_mean,
            "chlorophyll": result.chlorophyll_mean,
            "biomass": result.biomass_mean
        })
    
    return report_data

@router.get("/list")
async def list_reports(db: Session = Depends(get_db)):
    images = db.query(Image).order_by(Image.capture_date.desc()).limit(10).all()
    
    reports = []
    for i, image in enumerate(images):
        reports.append({
            "report_id": f"RPT_{image.id}_{i}",
            "date": image.capture_date.isoformat(),
            "name": f"{image.capture_date.strftime('%Y年%m月')}生长状况报告",
            "type": "生长状况",
            "area": f"区域{image.area_id or 'N/A'}"
        })
    
    return reports
