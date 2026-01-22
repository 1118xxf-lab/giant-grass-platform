"""
空间分析模块
用于分析巨菌草生长的空间分布特征
"""

import numpy as np
from typing import Dict, Tuple, List
from sklearn.cluster import KMeans
from scipy.ndimage import gaussian_filter

class SpatialAnalyzer:
    def __init__(self):
        self.data = None
        self.resolution = None
    
    def load_spatial_data(self, data: np.ndarray, resolution: float = 1.0) -> None:
        """加载空间数据"""
        self.data = data
        self.resolution = resolution
    
    def calculate_spatial_statistics(self) -> Dict:
        """计算空间统计量"""
        if self.data is None:
            raise ValueError("请先加载数据")
        
        stats = {
            'mean': float(np.mean(self.data)),
            'std': float(np.std(self.data)),
            'min': float(np.min(self.data)),
            'max': float(np.max(self.data)),
            'median': float(np.median(self.data)),
            'variance': float(np.var(self.data))
        }
        
        return stats
    
    def identify_homogeneous_zones(self, n_clusters: int = 3) -> Dict:
        """识别均质区域"""
        if self.data is None:
            raise ValueError("请先加载数据")
        
        data_reshaped = self.data.reshape(-1, 1)
        
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        labels = kmeans.fit_predict(data_reshaped)
        
        zones = labels.reshape(self.data.shape)
        
        cluster_stats = {}
        for i in range(n_clusters):
            mask = labels == i
            cluster_stats[i] = {
                'mean': float(np.mean(data_reshaped[mask])),
                'std': float(np.std(data_reshaped[mask])),
                'area': int(np.sum(mask))
            }
        
        return {
            'zones': zones,
            'cluster_stats': cluster_stats
        }
    
    def calculate_hotspots(self, threshold: float = None) -> Dict:
        """计算热点区域"""
        if self.data is None:
            raise ValueError("请先加载数据")
        
        if threshold is None:
            threshold = np.mean(self.data) + np.std(self.data)
        
        hotspots = self.data > threshold
        coldspots = self.data < (np.mean(self.data) - np.std(self.data))
        
        hotspot_area = np.sum(hotspots) * (self.resolution ** 2)
        coldspot_area = np.sum(coldspots) * (self.resolution ** 2)
        
        return {
            'hotspot_mask': hotspots,
            'coldspot_mask': coldspots,
            'hotspot_area': hotspot_area,
            'coldspot_area': coldspot_area,
            'threshold': threshold
        }
    
    def calculate_spatial_autocorrelation(self, window_size: int = 3) -> Dict:
        """计算空间自相关"""
        if self.data is None:
            raise ValueError("请先加载数据")
        
        padded = np.pad(self.data, window_size // 2, mode='reflect')
        
        local_means = []
        local_stds = []
        
        for i in range(self.data.shape[0]):
            for j in range(self.data.shape[1]):
                window = padded[i:i+window_size, j:j+window_size]
                local_means.append(np.mean(window))
                local_stds.append(np.std(window))
        
        moran_i = np.corrcoef(self.data.flatten(), local_means)[0, 1]
        
        return {
            'moran_i': float(moran_i),
            'local_mean': float(np.mean(local_means)),
            'local_std': float(np.mean(local_stds))
        }
    
    def generate_heatmap_data(self) -> List[List]:
        """生成热力图数据"""
        if self.data is None:
            raise ValueError("请先加载数据")
        
        heatmap_data = []
        for i in range(self.data.shape[0]):
            for j in range(self.data.shape[1]):
                heatmap_data.append([j, i, float(self.data[i, j])])
        
        return heatmap_data
