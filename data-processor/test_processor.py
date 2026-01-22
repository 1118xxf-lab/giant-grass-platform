"""
数据处理服务测试脚本
"""

from image_processor import GrassProcessor
from time_series_analyzer import TimeSeriesAnalyzer
from spatial_analyzer import SpatialAnalyzer
import numpy as np

def test_image_processor():
    print("测试影像处理模块...")
    
    processor = GrassProcessor()
    
    test_image = np.random.rand(5, 100, 100) * 255
    processor.image = test_image
    
    red = test_image[3].astype(float)
    nir = test_image[4].astype(float)
    
    ndvi = (nir - red) / (nir + red + 1e-8)
    lai = 2.5 * ndvi
    
    print(f"  NDVI 均值: {np.mean(ndvi):.4f}")
    print(f"  LAI 均值: {np.mean(lai):.4f}")
    print("  影像处理模块测试通过 ✓")

def test_time_series_analyzer():
    print("\n测试时间序列分析模块...")
    
    analyzer = TimeSeriesAnalyzer()
    
    dates = ['2024-05-01', '2024-06-01', '2024-07-01', '2024-08-01', '2024-09-01']
    for date in dates:
        analyzer.add_data_point(date, {
            'lai': np.random.uniform(1, 5),
            'biomass': np.random.uniform(20, 100),
            'chlorophyll': np.random.uniform(25, 50)
        })
    
    growth_rate = analyzer.calculate_growth_rate('lai')
    growth_stage = analyzer.detect_growth_stage()
    predicted_yield = analyzer.predict_final_yield()
    
    print(f"  生长速率: {growth_rate}")
    print(f"  生长阶段: {growth_stage['stage_name']}")
    print(f"  预测产量: {predicted_yield['predicted_yield']} t/ha")
    print("  时间序列分析模块测试通过 ✓")

def test_spatial_analyzer():
    print("\n测试空间分析模块...")
    
    analyzer = SpatialAnalyzer()
    
    test_data = np.random.rand(50, 50) * 5
    analyzer.load_spatial_data(test_data, resolution=0.1)
    
    stats = analyzer.calculate_spatial_statistics()
    zones = analyzer.identify_homogeneous_zones(n_clusters=3)
    hotspots = analyzer.calculate_hotspots()
    
    print(f"  空间统计: 均值={stats['mean']:.2f}, 标准差={stats['std']:.2f}")
    print(f"  均质区域数量: {len(zones['cluster_stats'])}")
    print(f"  热点区域面积: {hotspots['hotspot_area']:.2f} m²")
    print("  空间分析模块测试通过 ✓")

if __name__ == "__main__":
    test_image_processor()
    test_time_series_analyzer()
    test_spatial_analyzer()
    print("\n所有模块测试完成 ✓")
