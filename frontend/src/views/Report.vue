<template>
  <div class="report">
    <el-card>
      <template #header>
        <div style="display: flex; justify-content: space-between; align-items: center">
          <span>生长评估报告</span>
          <el-button type="primary" @click="generateReport">生成报告</el-button>
        </div>
      </template>

      <el-form :model="reportForm" label-width="120px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="开始日期">
              <el-date-picker v-model="reportForm.startDate" type="date" style="width: 100%"></el-date-picker>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="结束日期">
              <el-date-picker v-model="reportForm.endDate" type="date" style="width: 100%"></el-date-picker>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="监测区域">
              <el-select v-model="reportForm.area" placeholder="选择区域" style="width: 100%">
                <el-option label="区域A" value="area_a"></el-option>
                <el-option label="区域B" value="area_b"></el-option>
                <el-option label="区域C" value="area_c"></el-option>
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="报告类型">
              <el-select v-model="reportForm.type" placeholder="选择类型" style="width: 100%">
                <el-option label="生长状况报告" value="growth"></el-option>
                <el-option label="产量评估报告" value="yield"></el-option>
                <el-option label="异常预警报告" value="anomaly"></el-option>
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
    </el-card>

    <el-card style="margin-top: 20px">
      <template #header>
        <span>历史报告</span>
      </template>
      <el-table :data="reports" style="width: 100%">
        <el-table-column prop="date" label="生成日期" width="180"></el-table-column>
        <el-table-column prop="name" label="报告名称"></el-table-column>
        <el-table-column prop="type" label="类型" width="150"></el-table-column>
        <el-table-column prop="area" label="区域" width="120"></el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button link type="primary" size="small">查看</el-button>
            <el-button link type="primary" size="small">下载</el-button>
            <el-button link type="danger" size="small">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { ElMessage } from 'element-plus'

const reportForm = ref({
  startDate: '',
  endDate: '',
  area: '',
  type: ''
})

const reports = ref([
  { date: '2024-10-15', name: '10月生长状况报告', type: '生长状况', area: '区域A' },
  { date: '2024-09-15', name: '9月生长状况报告', type: '生长状况', area: '区域A' },
  { date: '2024-08-15', name: '8月生长状况报告', type: '生长状况', area: '区域B' }
])

const generateReport = () => {
  ElMessage.success('报告生成中，请稍后查看...')
}
</script>
