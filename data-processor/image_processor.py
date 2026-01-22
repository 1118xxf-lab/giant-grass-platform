"""
巨菌草数据处理模块
用于处理无人机遥感影像，反演生理参数
"""

import numpy as np
import rasterio
from rasterio.windows import Window
import cv2
from typing import Tuple, Dict, Optional
import json

class GrassProcessor:
    def __init__(self):
        self.image = None
        self.metadata = {}
    
    def load_image(self, image_path: str) -> None:
        """加载影像"""
        with rasterio.open(image_path) as src:
            self.image = src.read()
            self.metadata = src.meta
    
    def calculate_ndvi(self) -> np.ndarray:
        """计算归一化植被指数 (NDVI)"""
        if self.image is None:
            raise ValueError("请先加载影像")
        
        red = self.image[3].astype(float)
        nir = self.image[4].astype(float)
        
        ndvi = (nir - red) / (nir + red + 1e-8)
        return ndvi
    
    def calculate_gndvi(self) -> np.ndarray:
        """计算绿度植被指数 (GNDVI)"""
        if self.image is None:
            raise ValueError("请先加载影像")
        
        green = self.image[2].astype(float)
        nir = self.image[4].astype(float)
        
        gndvi = (nir - green) / (nir + green + 1e-8)
        return gndvi
    
    def estimate_lai(self, ndvi: np.ndarray) -> np.ndarray:
        """基于NDVI反演叶面积指数 (LAI)"""
        lai = 2.5 * ndvi
        return lai
    
    def estimate_chlorophyll(self, gndvi: np.ndarray) -> np.ndarray:
        """基于GNDVI反演叶绿素含量"""
        chlorophyll = 50 * gndvi + 20
        return chlorophyll
    
    def estimate_biomass(self, lai: np.ndarray, chlorophyll: np.ndarray) -> np.ndarray:
        """基于LAI和叶绿素反演地上生物量"""
        biomass = 15 * lai + 0.5 * chlorophyll
        return biomass
    
    def process_image(self, image_path: str) -> Dict:
        """完整处理流程"""
        self.load_image(image_path)
        
        ndvi = self.calculate_ndvi()
        gndvi = self.calculate_gndvi()
        
        lai = self.estimate_lai(ndvi)
        chlorophyll = self.estimate_chlorophyll(gndvi)
        biomass = self.estimate_biomass(lai, chlorophyll)
        
        results = {
            'lai': {
                'mean': float(np.mean(lai)),
                'std': float(np.std(lai)),
                'max': float(np.max(lai)),
                'min': float(np.min(lai)),
                'data': lai
            },
            'chlorophyll': {
                'mean': float(np.mean(chlorophyll)),
                'std': float(np.std(chlorophyll)),
                'max': float(np.max(chlorophyll)),
                'min': float(np.min(chlorophyll)),
                'data': chlorophyll
            },
            'biomass': {
                'mean': float(np.mean(biomass)),
                'std': float(np.std(biomass)),
                'max': float(np.max(biomass)),
                'min': float(np.min(biomass)),
                'data': biomass
            },
            'ndvi': {
                'mean': float(np.mean(ndvi)),
                'data': ndvi
            }
        }
        
        return results
    
    def save_results(self, results: Dict, output_path: str) -> None:
        """保存处理结果"""
        summary = {
            'lai': {
                'mean': results['lai']['mean'],
                'std': results['lai']['std']
            },
            'chlorophyll': {
                'mean': results['chlorophyll']['mean'],
                'std': results['chlorophyll']['std']
            },
            'biomass': {
                'mean': results['biomass']['mean'],
                'std': results['biomass']['std']
            }
        }
        
        with open(output_path, 'w') as f:
            json.dump(summary, f, indent=2)
