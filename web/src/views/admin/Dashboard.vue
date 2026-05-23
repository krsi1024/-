<script setup>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import * as echarts from 'echarts'
import * as spotApi from '@/api/spot'
import * as routeApi from '@/api/route'
import * as foodApi from '@/api/food'
import { getVisitStats } from '@/api/visit'
import { 
  Location, 
  MapLocation, 
  ForkSpoon, 
  DataLine,
  ArrowRight
} from '@element-plus/icons-vue'

const router = useRouter()
const stats = ref({ spots: 0, routes: 0, foods: 0 })
const visitStats = ref({ today: 0, week: [] })
const trendChartRef = ref(null)
const pieChartRef = ref(null)
let trendChart = null
let pieChart = null

const initCharts = () => {
  if (trendChartRef.value) {
    trendChart = echarts.init(trendChartRef.value)
    trendChart.setOption({
      tooltip: { 
        trigger: 'axis',
        backgroundColor: '#fff',
        borderColor: '#e2e8f0',
        textStyle: { color: '#334155' },
        padding: [8, 12],
        axisPointer: { type: 'line', lineStyle: { color: '#e2e8f0' } }
      },
      grid: { left: '0%', right: '0%', bottom: '0%', top: '10%', containLabel: true },
      xAxis: { 
        type: 'category', 
        data: visitStats.value.week.map(d => d.date), 
        axisLine: { show: false }, 
        axisTick: { show: false },
        axisLabel: { color: '#94a3b8', margin: 16 } 
      },
      yAxis: { 
        type: 'value', 
        splitLine: { lineStyle: { type: 'dashed', color: '#f1f5f9' } }, 
        axisLabel: { color: '#94a3b8' } 
      },
      series: [{ 
        data: visitStats.value.week.map(d => d.count), 
        type: 'line', 
        smooth: true,
        showSymbol: false,
        lineStyle: { width: 3, color: '#10b981' },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16, 185, 129, 0.1)' },
            { offset: 1, color: 'rgba(16, 185, 129, 0)' }
          ])
        }
      }]
    })
  }
  
  if (pieChartRef.value) {
    pieChart = echarts.init(pieChartRef.value)
    pieChart.setOption({
      tooltip: { 
        trigger: 'item',
        backgroundColor: '#fff',
        borderColor: '#e2e8f0',
        textStyle: { color: '#334155' }
      },
      legend: { 
        bottom: '0', 
        left: 'center', 
        icon: 'circle',
        itemWidth: 8, 
        itemHeight: 8,
        textStyle: { color: '#64748b' }
      },
      color: ['#10b981', '#3b82f6', '#f59e0b'],
      series: [
        {
          type: 'pie',
          radius: ['60%', '80%'],
          center: ['50%', '42%'],
          avoidLabelOverlap: false,
          itemStyle: { borderRadius: 4, borderColor: '#fff', borderWidth: 2 },
          label: { show: false },
          labelLine: { show: false },
          data: [
            { value: stats.value.spots || 1, name: '景点' },
            { value: stats.value.routes || 1, name: '路线' },
            { value: stats.value.foods || 1, name: '美食' }
          ]
        }
      ]
    })
  }
}

const updatePieChart = () => {
  if (pieChart) {
    pieChart.setOption({
      series: [{
        data: [
          { value: stats.value.spots, name: '景点' },
          { value: stats.value.routes, name: '路线' },
          { value: stats.value.foods, name: '美食' }
        ]
      }]
    })
  }
}

const handleResize = () => {
  trendChart?.resize()
  pieChart?.resize()
}

onMounted(async () => {
  try {
    const [spots, routes, foods, visits] = await Promise.all([
      spotApi.getAllSpots(),
      routeApi.getAllRoutes(),
      foodApi.getAllFoods(),
      getVisitStats()
    ])
    stats.value = { spots: spots.length, routes: routes.length, foods: foods.length }
    visitStats.value = visits
  } catch (e) {}

  nextTick(() => {
    initCharts()
    window.addEventListener('resize', handleResize)
  })
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  trendChart?.dispose()
  pieChart?.dispose()
})
</script>

<template>
  <div class="dashboard-container">
    <div class="page-header">
      <h2>概览</h2>
      <p>系统运行数据统计</p>
    </div>

    <!-- Stats Grid -->
    <div class="stats-grid">
      <div class="stat-card" @click="router.push('/admin/spots')">
        <div class="stat-content">
          <div class="stat-label">景点总数</div>
          <div class="stat-value">{{ stats.spots }}</div>
        </div>
        <div class="stat-icon">
          <el-icon><Location /></el-icon>
        </div>
      </div>

      <div class="stat-card" @click="router.push('/admin/routes')">
        <div class="stat-content">
          <div class="stat-label">旅游路线</div>
          <div class="stat-value">{{ stats.routes }}</div>
        </div>
        <div class="stat-icon">
          <el-icon><MapLocation /></el-icon>
        </div>
      </div>

      <div class="stat-card" @click="router.push('/admin/foods')">
        <div class="stat-content">
          <div class="stat-label">美食推荐</div>
          <div class="stat-value">{{ stats.foods }}</div>
        </div>
        <div class="stat-icon">
          <el-icon><ForkSpoon /></el-icon>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-content">
          <div class="stat-label">今日访问</div>
          <div class="stat-value">{{ visitStats.today }}</div>
        </div>
        <div class="stat-icon">
          <el-icon><DataLine /></el-icon>
        </div>
      </div>
    </div>

    <!-- Charts Section -->
    <div class="charts-grid">
      <div class="chart-card main-chart">
        <div class="chart-header">
          <h3>访问量趋势</h3>
        </div>
        <div ref="trendChartRef" class="chart-container"></div>
      </div>

      <div class="chart-card side-chart">
        <div class="chart-header">
          <h3>数据分布</h3>
        </div>
        <div ref="pieChartRef" class="chart-container"></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard-container {
  display: flex;
  flex-direction: column;
  gap: 24px;
  max-width: 1400px;
  margin: 0 auto;
}

.page-header h2 {
  margin: 0 0 4px;
  font-size: 24px;
  font-weight: 600;
  color: #0f172a;
}

.page-header p {
  margin: 0;
  font-size: 14px;
  color: #64748b;
}

/* Stats Grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.stat-card {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border: 1px solid #e2e8f0;
  cursor: pointer;
  transition: all 0.2s ease;
}

.stat-card:hover {
  border-color: #cbd5e1;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.02);
}

.stat-content {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.stat-label {
  font-size: 14px;
  color: #64748b;
  font-weight: 500;
}

.stat-value {
  font-size: 32px;
  font-weight: 600;
  color: #0f172a;
  line-height: 1;
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: #f8fafc;
  color: #64748b;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  transition: all 0.2s ease;
}

.stat-card:hover .stat-icon {
  background: #f1f5f9;
  color: #0f172a;
}

/* Charts Grid */
.charts-grid {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 20px;
}

.chart-card {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
  border: 1px solid #e2e8f0;
}

.chart-header {
  margin-bottom: 24px;
}

.chart-header h3 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #0f172a;
}

.chart-container {
  height: 300px;
  width: 100%;
}

/* Responsive */
@media (max-width: 1200px) {
  .stats-grid { grid-template-columns: repeat(2, 1fr); }
  .charts-grid { grid-template-columns: 1fr; }
}

@media (max-width: 768px) {
  .stats-grid { grid-template-columns: 1fr; }
}
</style>