# novelweb

This template should help get you started developing with Vue 3 in Vite.

## Recommended IDE Setup

[VS Code](https://code.visualstudio.com/) + [Vue (Official)](https://marketplace.visualstudio.com/items?itemName=Vue.volar) (and disable Vetur).

## Recommended Browser Setup

- Chromium-based browsers (Chrome, Edge, Brave, etc.):
  - [Vue.js devtools](https://chromewebstore.google.com/detail/vuejs-devtools/nhdogjmejiglipccpnnnanhbledajbpd) 
  - [Turn on Custom Object Formatter in Chrome DevTools](http://bit.ly/object-formatters)
- Firefox:
  - [Vue.js devtools](https://addons.mozilla.org/en-US/firefox/addon/vue-js-devtools/)
  - [Turn on Custom Object Formatter in Firefox DevTools](https://fxdx.dev/firefox-devtools-custom-object-formatters/)

## Customize configuration

See [Vite Configuration Reference](https://vite.dev/config/).

## Project Setup

```sh
npm install
```

### Compile and Hot-Reload for Development

```sh
npm run dev
```

### Compile and Minify for Production

```sh
npm run build
```


周环比计算逻辑:
1. 总字数环比 (wordCountTrend)
上周: 2周前~1周前新增小说的字数总和
本周: 1周前~现在新增小说的字数总和
公式: (本周 - 上周) / 上周 × 100%
2. 总点击量环比 (viewCountTrend)
上周: 2周前~1周前的阅读记录数
本周: 1周前~现在的阅读记录数
公式: (本周 - 上周) / 上周 × 100%
3. 总互动数环比 (interactionTrend)
上周: 2周前~1周前的评论数+推荐票数
本周: 1周前~现在的评论数+推荐票数
公式: (本周 - 上周) / 上周 × 100%
4. 转化率环比 (conversionRateTrend)
上周转化率: 上周新增书架数 / 上周阅读数 × 100%
本周转化率: 本周新增书架数 / 本周阅读数 × 100%
公式: (本周转化率 - 上周转化率) / 上周转化率 × 100%