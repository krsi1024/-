<template>
  <div class="article-card" @click="$emit('click')">
    <div class="article-card__cover">
      <img :src="coverImage || defaultCover" alt="" />
    </div>
    <span class="article-card__category" v-if="category">{{ category }}</span>
    <div class="article-card__overlay">
      <h4 class="article-card__title">{{ title }}</h4>
      <p class="article-card__summary" v-if="summary">{{ summary }}</p>
      <div class="article-card__meta">
        <span v-if="viewCount !== undefined">{{ viewCount || 0 }} 次阅读</span>
        <span v-if="time">{{ time }}</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import defaultCover from '@/assets/images/empty-novel.webp'

defineProps({
  coverImage: String,
  title: String,
  summary: String,
  viewCount: [Number, String],
  time: String,
  category: String,
})

defineEmits(['click'])
</script>

<style lang="scss" scoped>
.article-card {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  cursor: pointer;
  height: 320px;
  transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);

  &:hover {
    transform: translateY(-6px);
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
  }

  &__cover {
    position: absolute;
    inset: 0;

    img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.5s ease;
    }
  }

  &:hover &__cover img {
    transform: scale(1.08);
  }

  &__overlay {
    position: absolute;
    inset: 0;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    padding: 24px;
    color: #fff;

    &::before {
      content: '';
      position: absolute;
      inset: 0;
      background: linear-gradient(to top, rgba(0, 0, 0, 0.5) 0%, transparent 60%);
      backdrop-filter: blur(6px);
      -webkit-backdrop-filter: blur(6px);
      mask-image: linear-gradient(to top, black 0%, black 35%, transparent 60%);
      -webkit-mask-image: linear-gradient(to top, black 0%, black 35%, transparent 60%);
      transition: all 0.3s;
    }
  }

  &:hover &__overlay::before {
    backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px);
    background: linear-gradient(to top, rgba(0, 0, 0, 0.6) 0%, transparent 65%);
    mask-image: linear-gradient(to top, black 0%, black 40%, transparent 65%);
    -webkit-mask-image: linear-gradient(to top, black 0%, black 40%, transparent 65%);
  }

  &__title {
    position: relative;
    font-size: 17px;
    font-weight: 600;
    line-height: 1.4;
    margin: 0 0 8px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.4);
  }

  &__summary {
    position: relative;
    font-size: 13px;
    color: rgba(255, 255, 255, 0.85);
    line-height: 1.5;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    margin: 0 0 12px;
  }

  &__category {
    position: absolute;
    top: 8px;
    left: 8px;
    z-index: 2;
    font-size: 11px;
    font-weight: 600;
    color: #fff;
    background: #319f5fac;
    backdrop-filter: blur(10px);
    padding: 6px 10px;
    border-radius: 4px;
  }

  &__meta {
    position: relative;
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: rgba(255, 255, 255, 0.7);
  }
}
</style>
