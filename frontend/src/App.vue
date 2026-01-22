<template>
  <div id="app">
    <el-container>
      <el-header class="header">
        <div class="logo">巨菌草农业智慧云平台</div>
        <el-menu mode="horizontal" router>
          <el-menu-item index="/dashboard">数据概览</el-menu-item>
          <el-menu-item index="/visualization">时空分析</el-menu-item>
          <el-menu-item index="/growth">生长分析</el-menu-item>
          <el-menu-item index="/report">报告管理</el-menu-item>
        </el-menu>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script setup lang="ts">
</script>

<style scoped>
#app {
  min-height: 100vh;
  background: #f5f7fa;
}

.header {
  background: #fff;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: #409eff;
}
</style>
