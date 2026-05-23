<template>
  <button 
    :class="[
      `btn-${type}`,
      size,
      { 
        'is-loading': loading,
        'is-block': block  /* 1. 绑定 class */
      }
    ]" 
    :disabled="disabled || loading" 
    @click="handleClick"
  >
    <span class="shadow"></span>
    <span class="edge"></span>
    <span class="front text">
      <div v-if="loading" class="btn-loader">
        <svg viewBox="0 0 24 24" fill="none">
          <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="3" stroke-linecap="round"
            stroke-dasharray="32" />
        </svg>
      </div>
      <span v-else>
        <slot>{{ text }}</slot>
      </span>
    </span>
  </button>
</template>

<script setup>
const props = defineProps({
  text: { type: String, default: '' },
  type: {
    type: String,
    default: 'primary',
    validator: (v) => [
      'primary', 'secondary', 'ghost', 'danger', 
      'warning', 'info', 'success', 'dark', 'purple'
    ].includes(v)
  },
  size: {
    type: String,
    default: 'normal',
    validator: (v) => ['small', 'normal', 'large'].includes(v)
  },
  loading: Boolean,
  disabled: Boolean,
  block: Boolean // 2. 添加 prop 定义
})

const emit = defineEmits(['click'])

const handleClick = (evt) => {
  if (props.loading || props.disabled) return
  emit('click', evt)
}
</script>

<style scoped lang="scss">
button {
  position: relative;
  border: none;
  background: transparent;
  padding: 0;
  cursor: pointer;
  outline-offset: 4px;
  transition: filter 250ms;
  user-select: none;
  touch-action: manipulation;
  
  // 默认颜色
  --btn-front: #409eff;
  --btn-front-grad: linear-gradient(135deg, #409eff, #337ecc);
  --btn-edge: #2b5aa0;
  --btn-edge-grad: linear-gradient(to left, #2b5aa0 0%, #337ecc 8%, #337ecc 92%, #2b5aa0 100%);
  --btn-text: #ffffff;
  --btn-shadow: rgba(0, 0, 0, 0.25);
}

/* --- 新增：Block 样式 --- */
button.is-block {
  display: flex; /* 设置 flex 布局以便控制宽度 */
  width: 100%;   /* 容器宽度 100% */
}

button.is-block .front {
  width: 100%;   /* 正面内容宽度 100% */
  box-sizing: border-box; /* 确保 padding 不会撑破宽度 */
}
/* ---------------------- */

/* 1. Primary */
.btn-primary {
  --btn-front: #409eff;
  --btn-front-grad: linear-gradient(135deg, #409eff, #337ecc);
  --btn-edge: #2b5aa0;
  --btn-edge-grad: linear-gradient(to left, #2b5aa0 0%, #337ecc 8%, #337ecc 92%, #2b5aa0 100%);
  --btn-text: #ffffff;
}

/* ... (中间省略其他颜色的样式，保持不变) ... */

/* 2. Secondary */
.btn-secondary {
  --btn-front: #4f46e5;
  --btn-front-grad: linear-gradient(135deg, #6366f1, #4f46e5);
  --btn-edge: #3730a3;
  --btn-edge-grad: linear-gradient(to left, #3730a3 0%, #4338ca 8%, #4338ca 92%, #3730a3 100%);
  --btn-text: #ffffff;
}
/* 3. Info */
.btn-info {
  --btn-front: #0ea5e9;
  --btn-front-grad: linear-gradient(135deg, #38bdf8, #0ea5e9);
  --btn-edge: #0369a1;
  --btn-edge-grad: linear-gradient(to left, #0369a1 0%, #075985 8%, #075985 92%, #0369a1 100%);
  --btn-text: #ffffff;
}
/* 4. Success */
.btn-success {
  --btn-front: #10b981;
  --btn-front-grad: linear-gradient(135deg, #34d399, #10b981);
  --btn-edge: #047857;
  --btn-edge-grad: linear-gradient(to left, #047857 0%, #065f46 8%, #065f46 92%, #047857 100%);
  --btn-text: #ffffff;
}
/* 5. Warning */
.btn-warning {
  --btn-front: #f59e0b;
  --btn-front-grad: linear-gradient(135deg, #fbbf24, #f59e0b);
  --btn-edge: #b45309;
  --btn-edge-grad: linear-gradient(to left, #b45309 0%, #92400e 8%, #92400e 92%, #b45309 100%);
  --btn-text: #ffffff;
}
/* 6. Danger */
.btn-danger {
  --btn-front: #ef4444;
  --btn-front-grad: linear-gradient(135deg, #ef4444, #dc2626);
  --btn-edge: #991b1b;
  --btn-edge-grad: linear-gradient(to left, #991b1b 0%, #b91c1c 8%, #b91c1c 92%, #991b1b 100%);
  --btn-text: #ffffff;
}
/* 7. Dark */
.btn-dark {
  --btn-front: #374151; 
  --btn-front-grad: linear-gradient(135deg, #4b5563, #1f2937);
  --btn-edge: #000000;
  --btn-edge-grad: linear-gradient(to left, #000000 0%, #111827 8%, #111827 92%, #000000 100%);
  --btn-text: #ffffff;
}
/* 8. Purple */
.btn-purple {
  --btn-front: #a855f7;
  --btn-front-grad: linear-gradient(135deg, #c084fc, #9333ea);
  --btn-edge: #6b21a8;
  --btn-edge-grad: linear-gradient(to left, #581c87 0%, #6b21a8 8%, #6b21a8 92%, #581c87 100%);
  --btn-text: #ffffff;
}
/* 9. Ghost */
.btn-ghost {
  --btn-front: #f3f4f6;
  --btn-front-grad: linear-gradient(135deg, #ffffff, #f3f4f6);
  --btn-edge: #d1d5db;
  --btn-edge-grad: linear-gradient(to left, #d1d5db 0%, #e5e7eb 8%, #e5e7eb 92%, #d1d5db 100%);
  --btn-text: #374151;
  --btn-shadow: rgba(0, 0, 0, 0.1); 
}

/* Disabled 状态 */
button:disabled {
  cursor: not-allowed;
  filter: grayscale(0.8) brightness(1.1);
  opacity: 0.7;
  
  &:hover {
    filter: grayscale(0.8) brightness(1.1);
  }
  
  .front {
    transform: translateY(-4px);
  }
  .shadow {
    transform: translateY(2px);
  }
}

.shadow {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border-radius: 12px;
  background: var(--btn-shadow);
  will-change: transform;
  transform: translateY(2px);
  transition: transform 600ms cubic-bezier(.3, .7, .4, 1);
}

.edge {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border-radius: 12px;
  background: var(--btn-edge-grad); 
}

.front {
  display: flex;
  position: relative;
  align-items: center;
  justify-content: center;
  padding: 12px 28px;
  border-radius: 12px;
  font-size: 1rem;
  color: var(--btn-text);
  background: var(--btn-front-grad);
  will-change: transform;
  transform: translateY(-4px);
  transition: transform 600ms cubic-bezier(.3, .7, .4, 1);
}

button:not(:disabled):hover {
  filter: brightness(110%);
}

button:not(:disabled):hover .front {
  transform: translateY(-6px);
  transition: transform 250ms cubic-bezier(.3, .7, .4, 1.5);
}

button:not(:disabled):hover .shadow {
  transform: translateY(4px);
  transition: transform 250ms cubic-bezier(.3, .7, .4, 1.5);
}

button:not(:disabled):active .front {
  transform: translateY(-2px);
  transition: transform 34ms;
}

button:not(:disabled):active .shadow {
  transform: translateY(1px);
  transition: transform 34ms;
}

button:focus:not(:focus-visible) {
  outline: none;
}

.btn-loader {
  display: flex;
  align-items: center;
  justify-content: center;

  svg {
    width: 1.2em;
    height: 1.2em;
    animation: rotate 1s linear infinite;
  }
}

@keyframes rotate {
  100% {
    transform: rotate(360deg);
  }
}

.small .front {
  padding: 6px 16px;
  font-size: 13px;
  border-radius: 10px;
}

.normal .front {
  padding: 12px 28px;
}

.large .front {
  padding: 16px 36px;
  font-size: 1.25rem;
  border-radius: 14px;
}
</style>