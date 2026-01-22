"""
时间序列分析模块
用于分析巨菌草生长过程中的时空变化
"""

import numpy as np
from typing import List, Dict, Tuple
from scipy import stats
from sklearn.cluster import KMeans
import pandas as pd

class TimeSeriesAnalyzer:
    def __init__(self):
        self.data = []
    
    def add_data_point(self, date: str, metrics: Dict) -> None:
        """添加数据点"""
        self.data.append({
            'date': date,
            **metrics
        })
    
    def calculate_growth_rate(self, metric: str) -> List[float]:
        """计算生长速率"""
        df = pd.DataFrame(self.data)
        values = df[metric].values
        growth_rates = []
        
        for i in range(1, len(values)):
            rate = (values[i] - values[i-1]) / (values[i-1] + 1e-8) * 100
            growth_rates.append(rate)
        
        return growth_rates
    
    def detect_growth_stage(self) -> Dict:
        """检测生长阶段"""
        if not self.data:
            return {'stage': 'unknown'}
        
        df = pd.DataFrame(self.data)
        lai_values = df.get('lai', [0] * len(df)).values
        biomass_values = df.get('biomass', [0] * len(df)).values
        
        avg_lai = np.mean(lai_values)
        avg_biomass = np.mean(biomass_values)
        
        if avg_lai < 1.5 and avg_biomass < 20:
            stage = 'seedling'
            stage_name = '苗期'
        elif avg_lai < 2.5 and avg_biomass < 40:
            stage = 'tillering'
            stage_name = '分蘖期'
        elif avg_lai < 4.0 and avg_biomass < 70:
            stage = 'jointing'
            stage_name = '拔节期'
        elif avg_lai >= 4.0 and avg_biomass >= 70:
            stage = 'heading'
            stage_name = '抽穗期'
        else:
            stage = 'maturity'
            stage_name = '成熟期'
        
        return {
            'stage': stage,
            'stage_name': stage_name,
            'avg_lai': avg_lai,
            'avg_biomass': avg_biomass
        }
    
    def predict_final_yield(self) -> Dict:
        """预测最终产量"""
        if not self.data:
            return {'yield': 0}
        
        df = pd.DataFrame(self.data)
        biomass_values = df.get('biomass', [0] * len(df)).values
        
        latest_biomass = biomass_values[-1]
        
        predicted_yield = latest_biomass * 0.95
        
        return {
            'predicted_yield': round(predicted_yield, 2),
            'latest_biomass': latest_biomass
        }
    
    def detect_anomalies(self, metric: str, threshold_std: float = 2.0) -> List[Dict]:
        """检测异常值"""
        if not self.data:
            return []
        
        df = pd.DataFrame(self.data)
        values = df[metric].values
        
        mean = np.mean(values)
        std = np.std(values)
        
        anomalies = []
        for i, value in enumerate(values):
            z_score = abs(value - mean) / (std + 1e-8)
            if z_score > threshold_std:
                anomalies.append({
                    'index': i,
                    'date': self.data[i]['date'],
                    'value': value,
                    'expected': mean,
                    'z_score': z_score
                })
        
        return anomalies
    
    def calculate_trend(self, metric: str) -> Dict:
        """计算趋势"""
        if len(self.data) < 2:
            return {'trend': 'insufficient_data'}
        
        df = pd.DataFrame(self.data)
        values = df[metric].values
        
        x = np.arange(len(values))
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, values)
        
        if p_value < 0.05:
            if slope > 0:
                trend = 'increasing'
            else:
                trend = 'decreasing'
        else:
            trend = 'stable'
        
        return {
            'trend': trend,
            'slope': slope,
            'r_squared': r_value ** 2,
            'p_value': p_value
        }
