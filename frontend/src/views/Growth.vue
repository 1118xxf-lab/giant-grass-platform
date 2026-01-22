<template>
  <div class="growth">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card>
          <template #header>
            <span>生长阶段选择</span>
          </template>
          <el-select v-model="selectedStage" placeholder="选择生长阶段" style="width: 100%">
            <el-option label="苗期" value="seedling"></el-option>
            <el-option label="分蘖期" value="tillering"></el-option>
            <el-option label="拔节期" value="jointing"></el-option>
            <el-option label="抽穗期" value="heading"></el-option>
            <el-option label="成熟期" value="maturity"></el-option>
          </el-select>
        </el-card>
      </el-col>
      <el-col :span="16">
        <el-card>
          <template #header>
            <span>生长曲线对比</span>
          </template>
          <div ref="growthCurveChart" style="height: 300px"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>叶绿素含量变化</span>
          </template>
          <div ref="chlorophyllChart" style="height: 300px"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>生长指标关联分析</span>
          </template>
          <div ref="correlationChart" style="height: 300px"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import * as echarts from 'echarts'

const selectedStage = ref('jointing')
const growthCurveChart = ref()
const chlorophyllChart = ref()
const correlationChart = ref()

const initGrowthCurveChart = () => {
  const option = {
    tooltip: { trigger: 'axis' },
    legend: { data: ['当前年份', '历史平均', '理论值'] },
    xAxis: {
      type: 'category',
      data: ['5月', '6月', '7月', '8月', '9月', '10月']
    },
    yAxis: { type: 'value' },
    series: [
      {
        name: '当前年份',
        type: 'line',
        data: [15, 35, 68, 85, 92, 88]
      },
      {
        name: '历史平均',
        type: 'line',
        data: [12, 30, 62, 80, 85, 82]
      },
      {
        name: '理论值',
        type: 'line',
        data: [18, 38, 70, 88, 95, 90],
        lineStyle: { type: 'dashed' }
      }
    ]
  }
  echarts.init(growthCurveChart.value).setOption(option)
}

const initChlorophyllChart = () => {
  const option = {
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: ['5月', '6月', '7月', '8月', '9月', '10月']
    },
    yAxis: { type: 'value' },
    series: [{
      name: '叶绿素含量',
      type: 'bar',
      data: [35, 42, 48, 45, 38, 30]
    }]
  }
  echarts.init(chlorophyllChart.value).setOption(option)
}

const initCorrelationChart = () => {
  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'cross' }
    },
    xAxis: {
      type: 'category',
      data: ['5月', '6月', '7月', '8月', '9月', '10月']
    },
    yAxis: { type: 'value' },
    series: [
      {
        name: 'LAI',
        type: 'line',
        data: [1.2, 2.5, 4.1, 3.8, 3.2, 2.1]
      },
      {
        name: '叶绿素',
        type: 'line',
        yAxisIndex: 1,
        data: [35, 42, 48, 45, 38, 30]
      }
    ]
  }
  echarts.init(correlationChart.value).setOption(option)
}

onMounted(() => {
  initGrowthCurveChart()
  initChlorophyllChart()
  initCorrelationChart()
})
</script>
