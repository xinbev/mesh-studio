<template>
  <div class="animation-page">
    <section class="input-panel nv-panel">
      <div class="section-head">
        <p class="nv-kicker">IMAGE ANIMATION</p>
        <h2 class="nv-section-title">静态图动画生成</h2>
        <p>上传主体图和动作参考图，输入运动描述后生成动画预览。</p>
      </div>

      <div class="upload-grid">
        <div class="upload-zone" :class="{ filled: imageUrl }">
          <div v-if="imageUrl" class="image-preview-container">
            <img :src="imageUrl" class="image-preview" alt="主体图" />
            <button class="remove-button" type="button" @click="clearImage">移除</button>
          </div>
          <template v-else>
            <input type="file" @change="previewImage" accept="image/*" class="file-input" id="mainUpload" />
            <label for="mainUpload" class="upload-label">
              <strong>主体图片</strong>
              <span>上传需要动画化的图片</span>
            </label>
          </template>
        </div>

        <div class="upload-zone" :class="{ filled: imageUrl1 }">
          <div v-if="imageUrl1" class="image-preview-container">
            <img :src="imageUrl1" class="image-preview" alt="动作参考" />
            <button class="remove-button" type="button" @click="clearImage1">移除</button>
          </div>
          <template v-else>
            <input type="file" @change="previewImage1" accept="image/*" class="file-input" id="motionUpload" />
            <label for="motionUpload" class="upload-label">
              <strong>动作参考</strong>
              <span>上传姿态或运动参考</span>
            </label>
          </template>
        </div>
      </div>

      <label>
        <span class="nv-label">动作描述</span>
        <textarea class="nv-textarea compact" v-model="motionPrompt" placeholder="例如：角色向前跳跃，动作轻快，保持主体清晰" />
      </label>

      <button class="nv-button generate-button" type="button" @click="submit">生成动画</button>
    </section>

    <section class="result-panel nv-panel">
      <div class="result-head">
        <div>
          <p class="nv-kicker">ANIMATION PREVIEW</p>
          <h2 class="nv-section-title">动画预览</h2>
        </div>
        <span class="nv-status" :class="{ active: imageUrl2 }">{{ imageUrl2 ? "READY" : "WAITING" }}</span>
      </div>
      <div class="preview-frame">
        <img v-if="imageUrl2" :src="imageUrl2" alt="动画预览" />
        <div v-else class="empty-preview">
          <strong>等待生成</strong>
          <span>生成后的动画会显示在这里</span>
        </div>
      </div>
      <div class="result-actions">
        <button class="nv-button secondary" type="button">下载动画</button>
        <button class="nv-button" type="button">保存到资产库</button>
      </div>
    </section>
  </div>
</template>

<script setup name="animation">
import { ref } from "vue";

const imageFile = ref(null);
const imageFile1 = ref(null);
const imageUrl = ref("");
const imageUrl1 = ref("");
const imageUrl2 = ref("");
const motionPrompt = ref("");

const previewImage = (event) => {
  const file = event.target.files[0];
  if (file) {
    imageFile.value = file;
    imageUrl.value = URL.createObjectURL(file);
  }
};

const clearImage = () => {
  imageUrl.value = "";
  imageFile.value = null;
};

const previewImage1 = (event) => {
  const file = event.target.files[0];
  if (file) {
    imageFile1.value = file;
    imageUrl1.value = URL.createObjectURL(file);
  }
};

const clearImage1 = () => {
  imageUrl1.value = "";
  imageFile1.value = null;
};

function submit() {
  imageUrl2.value = "/tiaoyue.gif";
}
</script>

<style scoped lang="scss">
.animation-page {
  display: grid;
  grid-template-columns: minmax(420px, 0.9fr) minmax(0, 1.1fr);
  gap: 24px;
  min-height: calc(100vh - 156px);
}

.input-panel,
.result-panel {
  padding: 26px;
}

.section-head p:last-child {
  margin-top: 12px;
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}

.upload-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  margin: 28px 0 24px;
}

.upload-zone {
  display: grid;
  place-items: center;
  min-height: 260px;
  background: #080808;
  border: 1px dashed var(--color-border);
  border-radius: 2px;
}

.upload-zone.filled {
  border-style: solid;
}

.file-input {
  display: none;
}

.upload-label {
  display: grid;
  gap: 10px;
  color: var(--color-muted);
  text-align: center;
  cursor: pointer;
}

.upload-label strong {
  color: var(--color-text);
  font-size: 20px;
}

.image-preview-container {
  position: relative;
  width: 100%;
  min-height: 260px;
}

.image-preview {
  width: 100%;
  height: 260px;
  object-fit: contain;
}

.remove-button {
  position: absolute;
  right: 12px;
  bottom: 12px;
  min-height: 34px;
  padding: 0 12px;
  color: var(--color-text);
  background: rgba(0, 0, 0, 0.84);
  border: 1px solid var(--color-accent);
  border-radius: 2px;
  cursor: pointer;
}

.compact {
  min-height: 96px;
}

.generate-button {
  width: 100%;
  margin-top: 24px;
}

.result-panel {
  display: flex;
  flex-direction: column;
}

.result-head,
.result-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.preview-frame {
  display: grid;
  place-items: center;
  flex: 1;
  min-height: 520px;
  margin: 28px 0 22px;
  background: #080808;
  border: 1px solid var(--color-border-soft);
}

.preview-frame img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

.empty-preview {
  display: grid;
  gap: 8px;
  color: var(--color-muted);
  text-align: center;
}

.empty-preview strong {
  color: var(--color-text);
  font-size: 20px;
}

.result-actions button {
  flex: 1;
}

@media (max-width: 1160px) {
  .animation-page,
  .upload-grid {
    grid-template-columns: 1fr;
  }
}
</style>
