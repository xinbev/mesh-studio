<template>
  <div class="model-page">
    <section class="model-toolbar nv-panel">
      <div>
        <p class="nv-kicker">MODEL LIBRARY</p>
        <h2 class="nv-section-title">模型资产</h2>
        <p class="toolbar-desc">管理从图片转 3D 流程生成的模型文件，用于下载、预览和后续动画制作。</p>
      </div>
      <div class="toolbar-actions">
        <el-input v-model="input_myAssets" placeholder="搜索模型资产" :prefix-icon="Search" />
        <button class="filter-button active" type="button">GLB</button>
        <button class="filter-button" type="button">OBJ</button>
      </div>
    </section>

    <section class="model-grid">
      <article v-for="model in models" :key="model.title" class="model-card nv-panel">
        <div class="model-preview">
          <div class="axis-mark" aria-hidden="true"></div>
          <span>{{ model.code }}</span>
        </div>
        <div class="model-info">
          <h3>{{ model.title }}</h3>
          <p>{{ model.date }}</p>
          <div class="model-meta">
            <span class="nv-status">{{ model.format }}</span>
            <span>{{ model.size }}</span>
          </div>
        </div>
        <div class="model-actions">
          <button type="button">查看</button>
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
const models = [
  { code: "3D", title: "角色基础模型", date: "2024年8月1日", format: "GLB", size: "18.4 MB" },
  { code: "OBJ", title: "产品外壳模型", date: "2024年8月1日", format: "OBJ", size: "22.1 MB" },
  { code: "3D", title: "动画测试模型", date: "2024年8月1日", format: "GLB", size: "15.8 MB" },
  { code: "OBJ", title: "道具模型资产", date: "2024年8月1日", format: "OBJ", size: "12.7 MB" },
  { code: "3D", title: "风格化角色", date: "2024年8月1日", format: "GLB", size: "31.0 MB" },
  { code: "OBJ", title: "场景组件", date: "2024年8月1日", format: "OBJ", size: "28.6 MB" },
];
</script>

<style scoped lang="scss">
.model-page {
  display: grid;
  gap: 24px;
}

.model-toolbar {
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

.model-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
}

.model-card {
  overflow: hidden;
  transition: border-color 160ms ease, transform 160ms ease;
}

.model-card:hover {
  border-color: var(--color-accent);
  transform: translateY(-2px);
}

.model-preview {
  position: relative;
  display: grid;
  place-items: center;
  height: 230px;
  background:
    linear-gradient(90deg, rgba(255, 255, 255, 0.05) 1px, transparent 1px),
    linear-gradient(180deg, rgba(255, 255, 255, 0.05) 1px, transparent 1px),
    #080808;
  background-size: 28px 28px;
  border-bottom: 1px solid var(--color-border-soft);
}

.axis-mark {
  position: absolute;
  width: 86px;
  height: 86px;
  border: 1px solid rgba(118, 185, 0, 0.38);
  transform: rotate(45deg);
}

.axis-mark::before,
.axis-mark::after {
  content: "";
  position: absolute;
  background: rgba(118, 185, 0, 0.38);
}

.axis-mark::before {
  top: 50%;
  left: -28px;
  right: -28px;
  height: 1px;
}

.axis-mark::after {
  top: -28px;
  bottom: -28px;
  left: 50%;
  width: 1px;
}

.model-preview span {
  position: relative;
  z-index: 1;
  color: var(--color-accent);
  font-size: 42px;
  font-weight: 700;
  letter-spacing: -0.04em;
}

.model-info {
  padding: 18px;
}

.model-info h3 {
  font-size: 18px;
}

.model-info p {
  margin-top: 8px;
  color: var(--color-muted-2);
  font-size: 13px;
}

.model-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 18px;
  color: var(--color-muted);
  font-size: 13px;
  font-weight: 700;
}

.model-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  border-top: 1px solid var(--color-border-soft);
}

.model-actions button {
  min-height: 42px;
  color: var(--color-muted);
  background: transparent;
  border: none;
  border-right: 1px solid var(--color-border-soft);
  font-weight: 700;
  cursor: pointer;
}

.model-actions button:last-child {
  border-right: none;
}

.model-actions button:hover {
  color: var(--color-text-dark);
  background: var(--color-accent);
}

@media (max-width: 1100px) {
  .model-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 760px) {
  .model-toolbar,
  .toolbar-actions {
    align-items: stretch;
    flex-direction: column;
  }

  .toolbar-actions .el-input {
    width: 100%;
  }

  .model-grid {
    grid-template-columns: 1fr;
  }
}
</style>
