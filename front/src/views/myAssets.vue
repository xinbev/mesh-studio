<template>
  <div class="library-page">
    <section class="library-toolbar nv-panel">
      <div>
        <p class="nv-kicker">ASSET LIBRARY</p>
        <h2 class="nv-section-title">我的资产</h2>
        <p class="toolbar-desc">浏览最近生成内容，快速复用提示词、下载结果或继续进入创作流程。</p>
      </div>
      <div class="toolbar-actions">
        <el-input v-model="input_myAssets" placeholder="搜索资产名称" :prefix-icon="Search" />
        <button class="filter-button" type="button">全部类型</button>
        <button class="filter-button active" type="button">最近生成</button>
      </div>
    </section>

    <section class="summary-strip" aria-label="资产概览">
      <div class="nv-panel">
        <span>IMAGES</span>
        <strong>128</strong>
      </div>
      <div class="nv-panel">
        <span>MODELS</span>
        <strong>24</strong>
      </div>
      <div class="nv-panel">
        <span>ANIMATIONS</span>
        <strong>12</strong>
      </div>
    </section>

    <section class="asset-grid">
      <article v-for="asset in assets" :key="asset.src" class="asset-card nv-panel">
        <div class="asset-image">
          <img :src="asset.src" :alt="asset.title" />
          <span class="asset-index">{{ asset.index }}</span>
        </div>
        <div class="asset-info">
          <div>
            <h3>{{ asset.title }}</h3>
            <p>{{ asset.date }}</p>
          </div>
          <span class="nv-status">{{ asset.type }}</span>
        </div>
        <div class="asset-actions">
          <button type="button">复用</button>
          <button type="button">下载</button>
        </div>
      </article>
    </section>
  </div>
</template>

<script setup>
import { Search } from "@element-plus/icons-vue";
import { ref } from "vue";

const input_myAssets = ref("");
const assets = [
  { index: "01", title: "人物概念图", date: "2024年8月1日", type: "IMG", ratio: "tall", src: new URL("../assets/4-1.png", import.meta.url).href },
  { index: "02", title: "产品材质探索", date: "2024年8月1日", type: "IMG", ratio: "wide", src: new URL("../assets/4-6.png", import.meta.url).href },
  { index: "03", title: "角色正面设定", date: "2024年8月1日", type: "IMG", ratio: "tall", src: new URL("../assets/4-5.png", import.meta.url).href },
  { index: "04", title: "社交封面图", date: "2024年8月1日", type: "IMG", ratio: "wide", src: new URL("../assets/4-7.png", import.meta.url).href },
  { index: "05", title: "风格参考图", date: "2024年8月1日", type: "IMG", ratio: "wide", src: new URL("../assets/4-8.png", import.meta.url).href },
  { index: "06", title: "高性能视觉稿", date: "2024年8月1日", type: "IMG", ratio: "tall", src: new URL("../assets/4-2.png", import.meta.url).href },
  { index: "07", title: "动画关键帧", date: "2024年8月1日", type: "ANI", ratio: "wide", src: new URL("../assets/4-9.png", import.meta.url).href },
  { index: "08", title: "3D 转换参考", date: "2024年8月1日", type: "3D", ratio: "tall", src: new URL("../assets/4-4.png", import.meta.url).href },
];
</script>

<style scoped lang="scss">
.library-page {
  display: grid;
  gap: 24px;
}

.library-toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  padding: 24px;
  border-top: 3px solid var(--color-accent);
}

.toolbar-desc {
  max-width: 560px;
  margin-top: 10px;
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}

.toolbar-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.toolbar-actions .el-input {
  width: 360px;
}

.filter-button {
  min-height: 40px;
  padding: 0 14px;
  color: var(--color-muted);
  background: transparent;
  border: 1px solid var(--color-border);
  border-radius: 2px;
  font-weight: 700;
  cursor: pointer;
}

.filter-button:hover,
.filter-button.active {
  color: var(--color-text);
  border-color: var(--color-accent);
}

.summary-strip {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
}

.summary-strip > div {
  display: flex;
  align-items: end;
  justify-content: space-between;
  padding: 18px 20px;
}

.summary-strip span {
  color: var(--color-muted-2);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.12em;
}

.summary-strip strong {
  color: var(--color-accent-light);
  font-size: 28px;
}

.asset-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.asset-card {
  display: grid;
  grid-template-rows: 260px auto 40px;
  overflow: hidden;
  transition: border-color 160ms ease, transform 160ms ease;
}

.asset-card:hover {
  border-color: var(--color-accent);
  transform: translateY(-2px);
}

.asset-image {
  position: relative;
  display: grid;
  place-items: center;
  height: 260px;
  padding: 14px;
  background: #080808;
  border-bottom: 1px solid var(--color-border-soft);
}

.asset-image::before {
  content: "";
  position: absolute;
  inset: 14px;
  border: 1px solid rgba(255, 255, 255, 0.06);
  pointer-events: none;
}

.asset-index {
  position: absolute;
  top: 10px;
  left: 10px;
  display: grid;
  place-items: center;
  width: 34px;
  height: 24px;
  color: var(--color-text-dark);
  background: var(--color-accent);
  font-size: 12px;
  font-weight: 700;
}

.asset-image img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}

.asset-info {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 14px;
  padding: 16px;
  min-height: 86px;
}

.asset-info h3 {
  font-size: 16px;
  line-height: 1.3;
}

.asset-info p {
  margin-top: 6px;
  color: var(--color-muted-2);
  font-size: 13px;
}

.asset-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border-top: 1px solid var(--color-border-soft);
}

.asset-actions button {
  min-height: 40px;
  color: var(--color-muted);
  background: transparent;
  border: none;
  border-right: 1px solid var(--color-border-soft);
  font-weight: 700;
  cursor: pointer;
}

.asset-actions button:last-child {
  border-right: none;
}

.asset-actions button:hover {
  color: var(--color-text-dark);
  background: var(--color-accent);
}

@media (max-width: 1280px) {
  .asset-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}

@media (max-width: 900px) {
  .library-toolbar,
  .toolbar-actions {
    align-items: stretch;
    flex-direction: column;
  }

  .toolbar-actions .el-input {
    width: 100%;
  }

  .asset-grid {
    grid-template-columns: 1fr;
  }

  .summary-strip {
    grid-template-columns: 1fr;
  }
}
</style>
