from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from geoalchemy2 import Geometry
from datetime import datetime
from config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    capture_date = Column(DateTime)
    upload_date = Column(DateTime, default=datetime.utcnow)
    area_id = Column(Integer, ForeignKey("areas.id"))
    minio_path = Column(String)
    geometry = Column(Geometry('POLYGON'))
    processed = Column(Integer, default=0)

class Area(Base):
    __tablename__ = "areas"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(Text)
    geometry = Column(Geometry('POLYGON'))
    images = relationship("Image", backref="area")

class ProcessingResult(Base):
    __tablename__ = "processing_results"

    id = Column(Integer, primary_key=True, index=True)
    image_id = Column(Integer, ForeignKey("images.id"))
    lai_mean = Column(Float)
    lai_std = Column(Float)
    chlorophyll_mean = Column(Float)
    chlorophyll_std = Column(Float)
    biomass_mean = Column(Float)
    biomass_std = Column(Float)
    processing_date = Column(DateTime, default=datetime.utcnow)
