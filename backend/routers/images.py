from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from database import get_db, Image, ProcessingResult
from datetime import datetime
import shutil
import os

router = APIRouter()

@router.post("/upload")
async def upload_image(
    file: UploadFile = File(...),
    capture_date: str = None,
    area_id: int = None,
    db: Session = Depends(get_db)
):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{timestamp}_{file.filename}"
    
    os.makedirs("uploads", exist_ok=True)
    file_path = f"uploads/{filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    image = Image(
        filename=filename,
        capture_date=datetime.strptime(capture_date, "%Y-%m-%d") if capture_date else datetime.utcnow(),
        upload_date=datetime.utcnow(),
        area_id=area_id,
        minio_path=file_path
    )
    db.add(image)
    db.commit()
    db.refresh(image)
    
    return {"message": "上传成功", "image_id": image.id}

@router.get("/list")
async def list_images(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    images = db.query(Image).offset(skip).limit(limit).all()
    return images

@router.get("/{image_id}")
async def get_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="图片未找到")
    return image

@router.delete("/{image_id}")
async def delete_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="图片未找到")
    
    db.delete(image)
    db.commit()
    return {"message": "删除成功"}
