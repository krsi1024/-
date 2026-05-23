<script setup>
import { computed } from 'vue'
import { novelStatusMap, chapterStatusMap, userStatusMap, auditActionMap, riskLevelMap } from '@/utils/statusMap'

const props = defineProps({
  // 状态值：如 'active', 'banned', 'serial', 'finished'
  status: {
    type: String,
    required: true
  },
  // 状态类型：'novel' | 'chapter' | 'user' | 'audit' | 'risk'，用于自动选择对应的状态映射
  type: {
    type: String,
    default: 'novel'
  },
  // 文字映射字典（可选，如果提供则优先使用）
  dict: {
    type: Object,
    default: undefined
  }
})

// 根据类型获取默认字典
const getDefaultDict = () => {
  switch (props.type) {
    case 'novel':
      return novelStatusMap
    case 'chapter':
      return chapterStatusMap
    case 'user':
      return userStatusMap
    case 'audit':
      return auditActionMap
    case 'risk':
      return riskLevelMap
    default:
      return novelStatusMap
  }
}

// 计算显示的文字
const label = computed(() => {
  const map = props.dict || getDefaultDict()
  return map[props.status] || props.status
})
</script>

<template>
  <div class="status-dot" :class="status">
    {{ label }}
  </div>
</template>

<style lang="scss" scoped>
.status-dot {
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  color: var(--vt-c-text-sub, #606266);

  // 圆点基础样式
  &::before {
    content: '';
    display: inline-block;
    width: 6px;
    height: 6px;
    border-radius: 50%;
    margin-right: 6px;
    background-color: currentColor; // 默认跟随文字颜色
    position: relative;
    top: 1px;
  }

  // --- 状态颜色定义 ---
  // 1. 绿色系 (正常/连载/激活)
  &.active,&.serial {
    color: var(--vt-c-primary, #409eff);
    &::before {
      background: var(--vt-c-primary, #409eff);
      box-shadow: 0 0 0 2px rgba(64, 158, 255, 0.2); // 呼吸感光晕
    }
  }

  // 2. 红色系 (封禁/下架/危险)
  &.banned {
    color: #ff4d4f;
    &::before {
      background: #ff4d4f;
      box-shadow: none;
    }
  }

  // 3. 灰色系 (完结/离线)
  &.finished {
    color: #909399;
    &::before {
      background: #909399;
    }
  }

  // 4. 橙色系 (审核中)
  &.reviewing {
    color: #ff9800;
    &::before {
      background: #ff9800;
      box-shadow: 0 0 0 2px rgba(255, 152, 0, 0.2);
    }
  }

  // 5. 浅灰色系 (草稿)
  &.draft {
    color: #c0c4cc;
    &::before {
      background: #c0c4cc;
    }
  }

  // 6. 红色系 (审核失败)
  &.rejected {
    color: #f56c6c;
    &::before {
      background: #f56c6c;
    }
  }

  // 7. 深红色系 (已屏蔽)
  &.blocked {
    color: #dc3545;
    &::before {
      background: #dc3545;
      box-shadow: none;
    }
  }

  // 8. 绿色系 (已发布)
  &.published {
    color: #67c23a;
    &::before {
      background: #67c23a;
      box-shadow: 0 0 0 2px rgba(103, 194, 58, 0.2);
    }
  }

  // 9. 橙色系 (定时发布)
  &.scheduled {
    color: #e6a23c;
    &::before {
      background: #e6a23c;
      box-shadow: 0 0 0 2px rgba(230, 162, 60, 0.2);
    }
  }

  // 10. 审核操作 - 通过
  &.approve {
    color: #67c23a;
    &::before {
      background: #67c23a;
      box-shadow: 0 0 0 2px rgba(103, 194, 58, 0.2);
    }
  }

  // 11. 审核操作 - 驳回
  &.reject {
    color: #f56c6c;
    &::before {
      background: #f56c6c;
    }
  }

  // 12. 风险等级 - 高风险
  &.high {
    color: #f56c6c;
    &::before {
      background: #f56c6c;
    }
  }

  // 13. 风险等级 - 中风险
  &.warning {
    color: #e6a23c;
    &::before {
      background: #e6a23c;
      box-shadow: 0 0 0 2px rgba(230, 162, 60, 0.2);
    }
  }

  // 14. 风险等级 - 低风险/安全
  &.safe {
    color: #67c23a;
    &::before {
      background: #67c23a;
      box-shadow: 0 0 0 2px rgba(103, 194, 58, 0.2);
    }
  }
}
</style>