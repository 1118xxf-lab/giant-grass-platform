from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import images, metrics, analysis, reports

app = FastAPI(title="巨菌草农业智慧云平台API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(images.router, prefix="/api/images", tags=["images"])
app.include_router(metrics.router, prefix="/api/metrics", tags=["metrics"])
app.include_router(analysis.router, prefix="/api/analysis", tags=["analysis"])
app.include_router(reports.router, prefix="/api/reports", tags=["reports"])

@app.get("/")
async def root():
    return {"message": "巨菌草农业智慧云平台API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
