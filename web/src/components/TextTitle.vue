<template>
    <div class="text-box">
        <div class="title-box">
            <div class="title-icon">
                <slot name="icon"></slot>
            </div>
            <div class="title">
                <span>{{ enTitle }}</span>
                <p>{{ title }}</p>
            </div>
        </div>
        <router-link :to="moreLink" v-if="more">
            <div class="more" >
                <slot name="more">
                    <span>查看更多</span>
                    <el-icon><ArrowRight /></el-icon>
                </slot>
            </div>
        </router-link>
    </div>
</template>

<script setup>
import { ArrowRight } from '@element-plus/icons-vue'
defineProps({
    title: {
        type: String,
        default: ''
    },
    enTitle: {
        type: String,
        default: ''
    },
    more: {
        type: Boolean,
        default: true
    },
    moreLink: {
        type: String,
        default: ''
    }
})
</script>

<style lang="scss" scoped>
.text-box {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
    
    .title-box {
        display: flex;
        align-items: center;

        .title-icon {
            position: relative;
            top: 12px;
        }
    }

    .title {
        position: relative;

        >span {
            width: 600px !important;
            position: absolute;
            font-size: 46px;
            font-weight: bold;
            color: #e8f5ef;
        }

        >p {
            font-size: 28px;
            font-weight: bold;
            position: relative;
            z-index: 2;
            margin-top: 20px;

            &::after {
                content: '';
                display: inline-block;
                width: 100%;
                height: 8px;
                background: linear-gradient(to right, #409eff, #e0f8ea5d);
                position: absolute;
                bottom: 5px;
                left: 0;
                z-index: -1;
            }
        }
    }

    .more {
        display: flex;
        align-items: center;
        font-size: 12px;
        cursor: pointer;
        margin-top: 20px;
        
        &:hover {
            opacity: .7;
        }

        img {
            width: 15px;
            margin-left: 5px;
        }
    }
}
</style>