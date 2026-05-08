<template>
  <el-form class="creator-page" @submit.prevent="onSubmit">
    <section class="control-column nv-panel">
      <div class="section-head">
        <p class="nv-kicker">IMAGE TO IMAGE</p>
        <h2 class="nv-section-title">上传参考图并重绘</h2>
        <p>先上传图片，再输入目标描述和风格。系统将保留参考图结构并生成新结果。</p>
      </div>
      <div class="flow-rail" aria-label="重绘流程">
        <span class="active">01 参考图</span>
        <span>02 风格</span>
        <span>03 重绘</span>
      </div>

      <div class="upload-zone" :class="{ filled: imageUrl }">
        <div v-if="imageUrl" class="image-preview-container">
          <img :src="imageUrl" class="image-preview" alt="参考图预览" />
          <button class="remove-button" type="button" @click="clearImage">移除图片</button>
        </div>
        <template v-else>
          <input type="file" @change="previewImage" accept="image/*" class="file-input" id="imageUpload" />
          <label for="imageUpload" class="upload-label">
            <strong>上传参考图片</strong>
            <span>支持 JPG / PNG，建议使用清晰主体图</span>
          </label>
        </template>
      </div>

      <label>
        <span class="nv-label">生成描述</span>
        <textarea class="nv-textarea compact" v-model="prompt.forward" placeholder="描述希望重绘成什么效果" />
      </label>

      <div class="parameter-block">
        <div class="parameter-top">
          <span class="nv-label">生成步数</span>
          <strong>{{ value }}</strong>
        </div>
        <el-slider v-model="value" :min="5" :max="40" />
        <div class="parameter-note">
          <span>FAST</span>
          <span>QUALITY</span>
        </div>
      </div>

      <div>
        <span class="nv-label">风格模板</span>
        <div class="style-grid">
          <button
            v-for="style in styles"
            :key="style.name"
            class="style-card"
            :class="{ selected: selectedStyle === style.name }"
            type="button"
            @click="selectedStyle = style.name"
          >
            <img :src="style.imgSrc" :alt="style.name" />
            <span>{{ style.name }}</span>
          </button>
        </div>
      </div>

      <button class="nv-button generate-button" type="submit" :disabled="isButtonDisabled">
        {{ isButtonDisabled ? "生成中" : "开始重绘" }}
      </button>
    </section>

    <section class="result-column nv-panel">
      <div class="result-head">
        <div>
          <p class="nv-kicker">RESULT PREVIEW</p>
          <h2 class="nv-section-title">重绘结果</h2>
        </div>
        <span class="nv-status" :class="{ active: receivedImg }">{{ receivedImg ? "READY" : "WAITING" }}</span>
      </div>
      <div class="preview-frame">
        <div class="preview-corners" aria-hidden="true"></div>
        <img v-if="receivedImg" :src="receivedImg" alt="重绘图片预览" />
        <div v-else class="empty-preview">
          <strong>等待生成</strong>
          <span>上传参考图并点击开始重绘</span>
        </div>
      </div>
      <div class="result-actions">
        <button class="nv-button secondary" type="button" @click="downloadImage">下载图片</button>
        <button class="nv-button" type="button">保存到资产库</button>
      </div>
    </section>
  </el-form>
</template>

<script setup>
import { ref, getCurrentInstance } from "vue";
import message from "@/utils/Message";
import { getAccessToken } from "@/utils/token.js";
import { useRouter } from "vue-router";

const { proxy } = getCurrentInstance();
const router = useRouter();
const imageFile = ref(null);
const imageUrl = ref("");
const base64Img = ref("");

const previewImage = (event) => {
  const file = event.target.files[0];
  if (file) {
    imageFile.value = file;
    imageUrl.value = URL.createObjectURL(file);
    const reader = new FileReader();
    reader.readAsDataURL(file);
    reader.onload = () => {
      base64Img.value = reader.result;
    };
  }
};

const clearImage = () => {
  imageUrl.value = "";
  imageFile.value = null;
  base64Img.value = "";
};

const prompt = ref({ forward: "" });
const value = ref(20);
const styles = [
  { name: "动物森友会风格", imgSrc: "../../photo/styleSelect/1.png" },
  { name: "简约风", imgSrc: "../../photo/styleSelect/2.png" },
  { name: "手办风", imgSrc: "../../photo/styleSelect/3.png" },
  { name: "奇怪风", imgSrc: "../../photo/styleSelect/4.png" },
];
const selectedStyle = ref(styles[0].name);
const api = {
  img2img: "img2img",
};
const receivedImg = ref("");
const isButtonDisabled = ref(false);

const onSubmit = async () => {
  const token = getAccessToken();
  if (token == null) {
    message.error("登录失效，请重新登录");
    router.push("/interface");
    return;
  }
  if (!base64Img.value) {
    message.error("请先上传参考图片");
    return;
  }

  const requestData = {
    steps: value.value,
    prompt: prompt.value.forward,
    maskBlur: 4,
    lora1: selectedStyle.value,
    lora2: selectedStyle.value === "奇怪风" ? "奇怪风" : "手办风",
    init_img: base64Img.value,
  };

  isButtonDisabled.value = true;
  const result = await proxy.Request({
    url: api.img2img,
    params: requestData,
    dataType: "json",
  });

  if (result) {
    receivedImg.value = result;
  }
  isButtonDisabled.value = false;
};

const generateRandomFileName = () => {
  const timestamp = new Date().getTime();
  const randomString = Math.random().toString(36).substring(7);
  return `image_${timestamp}_${randomString}.png`;
};

const downloadImage = () => {
  if (!receivedImg.value) {
    message.error("请先生成图片");
    return;
  }
  const link = document.createElement("a");
  link.href = receivedImg.value;
  link.download = generateRandomFileName();
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
};
</script>

<style scoped lang="scss">
.creator-page {
  display: grid;
  grid-template-columns: minmax(420px, 0.9fr) minmax(0, 1.1fr);
  gap: 24px;
  min-height: calc(100vh - 156px);
}

.control-column,
.result-column {
  padding: 26px;
}

.control-column {
  border-top: 3px solid var(--color-accent);
}

.result-column {
  border-top: 3px solid #ffffff;
}

.section-head p:last-child {
  margin-top: 12px;
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}

.flow-rail {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1px;
  margin-top: 22px;
  border: 1px solid var(--color-border-soft);
  background: var(--color-border-soft);
}

.flow-rail span {
  min-height: 34px;
  display: grid;
  place-items: center;
  color: var(--color-muted-2);
  background: #0b0b0b;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.flow-rail .active {
  color: var(--color-text-dark);
  background: var(--color-accent);
}

.upload-zone {
  display: grid;
  place-items: center;
  min-height: 260px;
  margin: 28px 0 24px;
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
  height: 100%;
  min-height: 260px;
}

.image-preview {
  width: 100%;
  height: 100%;
  min-height: 260px;
  object-fit: contain;
}

.remove-button {
  position: absolute;
  right: 14px;
  bottom: 14px;
  min-height: 36px;
  padding: 0 12px;
  color: var(--color-text);
  background: rgba(0, 0, 0, 0.84);
  border: 1px solid var(--color-accent);
  border-radius: 2px;
  cursor: pointer;
}

.compact {
  min-height: 92px;
}

.parameter-block {
  margin: 24px 0;
  padding: 16px;
  background: #0d0d0d;
  border: 1px solid var(--color-border-soft);
}

.parameter-top,
.result-head,
.result-actions {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.parameter-top strong {
  color: var(--color-accent);
  font-size: 20px;
}

.parameter-note {
  display: flex;
  justify-content: space-between;
  color: var(--color-muted-2);
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.12em;
}

.style-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}

.style-card {
  display: grid;
  grid-template-columns: 82px 1fr;
  align-items: center;
  gap: 14px;
  min-height: 96px;
  padding: 10px;
  color: var(--color-text);
  text-align: left;
  background: #0d0d0d;
  border: 1px solid var(--color-border-soft);
  border-radius: 2px;
  cursor: pointer;
}

.style-card:hover,
.style-card.selected {
  border: 2px solid var(--color-accent);
  padding: 9px;
}

.style-card.selected {
  box-shadow: var(--shadow-accent);
}

.style-card img {
  width: 82px;
  height: 72px;
  object-fit: cover;
}

.style-card span {
  font-size: 14px;
  font-weight: 700;
  line-height: 1.4;
}

.generate-button {
  width: 100%;
  margin-top: 24px;
}

.generate-button:disabled {
  cursor: wait;
  opacity: 0.7;
}

.result-column {
  display: flex;
  flex-direction: column;
}

.preview-frame {
  position: relative;
  display: grid;
  place-items: center;
  flex: 1;
  min-height: 520px;
  margin: 28px 0 22px;
  background:
    linear-gradient(90deg, rgba(255, 255, 255, 0.035) 1px, transparent 1px),
    linear-gradient(180deg, rgba(255, 255, 255, 0.035) 1px, transparent 1px),
    #080808;
  background-size: 28px 28px;
  border: 1px solid var(--color-border-soft);
}

.preview-corners::before,
.preview-corners::after {
  content: "";
  position: absolute;
  width: 34px;
  height: 34px;
  border-color: var(--color-accent);
  pointer-events: none;
}

.preview-corners::before {
  top: 14px;
  left: 14px;
  border-top: 2px solid;
  border-left: 2px solid;
}

.preview-corners::after {
  right: 14px;
  bottom: 14px;
  border-right: 2px solid;
  border-bottom: 2px solid;
}

.preview-frame img {
  width: 100%;
  height: 100%;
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
  .creator-page {
    grid-template-columns: 1fr;
  }
}
</style>
