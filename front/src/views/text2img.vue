<template>
  <div class="creator-page">
    <section class="control-column nv-panel">
      <div class="section-head">
        <p class="nv-kicker">TEXT TO IMAGE</p>
        <h2 class="nv-section-title">输入内容</h2>
        <p>描述主体、环境、材质和最终用途。先完成提示词，再选择风格与生成步数。</p>
      </div>
      <div class="flow-rail" aria-label="生成流程">
        <span class="active">01 输入</span>
        <span>02 参数</span>
        <span>03 生成</span>
      </div>

      <el-form @submit.prevent="onSubmit" class="creator-form">
        <label>
          <span class="nv-label">正向提示词</span>
          <textarea class="nv-textarea" v-model="prompt.forward" placeholder="例如：一台高性能桌面 AI 工作站，黑色金属外壳，绿色性能信号灯，产品摄影" />
        </label>

        <label>
          <span class="nv-label">反向提示词</span>
          <textarea class="nv-textarea compact" v-model="prompt.backward" placeholder="例如：低清晰度、变形、杂乱背景" />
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
          {{ isButtonDisabled ? "生成中" : "开始生成" }}
        </button>
      </el-form>
    </section>

    <section class="result-column nv-panel">
      <div class="result-head">
        <div>
          <p class="nv-kicker">RESULT PREVIEW</p>
          <h2 class="nv-section-title">生成结果</h2>
        </div>
        <span class="nv-status" :class="{ active: base64Image }">{{ base64Image ? "READY" : "WAITING" }}</span>
      </div>

      <div class="preview-frame">
        <div class="preview-corners" aria-hidden="true"></div>
        <img v-if="base64Image" :src="base64Image" alt="生成图片预览" />
        <div v-else class="empty-preview">
          <strong>等待生成</strong>
          <span>结果会显示在这里</span>
        </div>
      </div>

      <div class="result-actions">
        <button class="nv-button secondary" type="button" @click="downloadImage">下载图片</button>
        <button class="nv-button" type="button">保存到资产库</button>
      </div>
    </section>
  </div>
</template>

<script setup name="text2dimg">
import { ref, getCurrentInstance } from "vue";
import message from "@/utils/Message";
import { getAccessToken } from "@/utils/token.js";
import { useRouter } from "vue-router";

const router = useRouter();
const { proxy } = getCurrentInstance();

const base64Image = ref("");
const prompt = ref({ forward: "", backward: "" });
const value = ref(20);
const api = {
  txt2img: "txt2img",
};
const styles = [
  { name: "动物森友会风格", imgSrc: "../../photo/styleSelect/1.png" },
  { name: "简约风", imgSrc: "../../photo/styleSelect/2.png" },
  { name: "手办风", imgSrc: "../../photo/styleSelect/3.png" },
  { name: "卡通物品风", imgSrc: "../../photo/styleSelect/4.png" },
];
const selectedStyle = ref(styles[0].name);
const isButtonDisabled = ref(false);

const onSubmit = async () => {
  const token = getAccessToken();
  if (token == null) {
    message.error("登录失效，请重新登录");
    router.push("/interface");
    return;
  }

  const requestData = {
    steps: value.value,
    seeds: 1,
    prompt: prompt.value.forward,
    maskBlur: 4,
    lora1: selectedStyle.value,
  };

  isButtonDisabled.value = true;
  const result = await proxy.Request({
    url: api.txt2img,
    params: requestData,
    dataType: "json",
  });

  if (result) {
    base64Image.value = result;
  }
  isButtonDisabled.value = false;
};

const generateRandomFileName = () => {
  const timestamp = new Date().getTime();
  const randomString = Math.random().toString(36).substring(7);
  return `image_${timestamp}_${randomString}.png`;
};

const downloadImage = () => {
  if (!base64Image.value) {
    message.error("请先生成图片");
    return;
  }
  const link = document.createElement("a");
  link.href = base64Image.value;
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

.creator-form {
  display: grid;
  gap: 24px;
  margin-top: 28px;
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

.compact {
  min-height: 78px;
}

.parameter-block {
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
