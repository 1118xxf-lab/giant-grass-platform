<template>
  <div class="visualization">
    <el-card>
      <template #header>
        <span>空间分布可视化</span>
      </template>
      <div id="map" style="height: 500px"></div>
    </el-card>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>生理参数热力图</span>
          </template>
          <div ref="heatmapChart" style="height: 300px"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import mapboxgl from 'mapbox-gl'
import * as echarts from 'echarts'

const heatmapChart = ref()

const initMap = () => {
  mapboxgl.accessToken = 'your_mapbox_token_here'
  new mapboxgl.Map({
    container: 'map',
    style: 'mapbox://styles/mapbox/satellite-v9',
    center: [113.5, 23.0],
    zoom: 13
  })
}

const initHeatmap = () => {
  const option = {
    visualMap: {
      min: 0,
      max: 5,
      calculable: true,
      orient: 'horizontal',
      left: 'center',
      bottom: '0%',
      inRange: {
        color: ['#50a3ba', '#eac736', '#d94e5d']
      }
    },
    tooltip: {
      position: 'top'
    },
    grid: {
      height: '70%',
      top: '10%'
    },
    xAxis: {
      type: 'category',
      data: Array.from({ length: 20 }, (_, i) => i),
      show: false
    },
    yAxis: {
      type: 'category',
      data: Array.from({ length: 20 }, (_, i) => i),
      show: false
    },
    series: [{
      type: 'heatmap',
      data: generateData(20, 20),
      label: {
        show: false
      },
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  }

  echarts.init(heatmapChart.value).setOption(option)
}

const generateData = (countX: number, countY: number) => {
  const data = []
  for (let i = 0; i < countX; i++) {
    for (let j = 0; j < countY; j++) {
      data.push([i, j, Math.random() * 5])
    }
  }
  return data
}

onMounted(() => {
  initMap()
  initHeatmap()
})
</script>

<style scoped>
#map {
  border-radius: 4px;
}
</style>
