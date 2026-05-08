<template>
  <div class="three-page">
    <el-form class="input-panel nv-panel" @submit.prevent="onSubmit">
      <div class="section-head">
        <p class="nv-kicker">IMAGE TO 3D</p>
        <h2 class="nv-section-title">图片转 3D 模型</h2>
        <p>上传清晰主体图片，生成后可在右侧查看模型并下载资产。</p>
      </div>

      <div class="upload-zone" :class="{ filled: imageUrl }">
        <div v-if="imageUrl" class="image-preview-container">
          <img :src="imageUrl" class="image-preview" alt="3D 参考图" />
          <button class="remove-button" type="button" @click="clearImage">移除图片</button>
        </div>
        <template v-else>
          <input type="file" @change="previewImage" accept="image/*" class="file-input" id="fileUpload3d" />
          <label for="fileUpload3d" class="upload-label">
            <strong>上传转换图片</strong>
            <span>推荐单一主体、背景干净、轮廓完整</span>
          </label>
        </template>
      </div>

      <div class="model-options">
        <label>
          <span class="nv-label">搜索参考资产</span>
          <el-input v-model="input1" placeholder="搜索模型或模板" :prefix-icon="Search" />
        </label>
        <label>
          <span class="nv-label">输出类型</span>
          <el-select v-model="value" placeholder="选择格式">
            <el-option v-for="item in lists" :key="item.value" :label="item.label" :value="item.value" />
          </el-select>
        </label>
      </div>

      <div class="spec-grid">
        <div>
          <strong>GLB</strong>
          <span>网页预览优先</span>
        </div>
        <div>
          <strong>OBJ</strong>
          <span>建模软件兼容</span>
        </div>
      </div>

      <button class="nv-button generate-button" type="submit" :disabled="isButtonDisabled">
        {{ isButtonDisabled ? "转换中" : "开始转换" }}
      </button>
    </el-form>

    <section class="model-viewer nv-panel">
      <div class="result-head">
        <div>
          <p class="nv-kicker">MODEL VIEWER</p>
          <h2 class="nv-section-title">3D 预览</h2>
        </div>
        <span class="nv-status active">WEBGL</span>
      </div>
      <div class="viewer-frame" ref="container"></div>
      <div class="result-actions">
        <button class="nv-button secondary" type="button" @click="downloadModel">下载模型</button>
        <button class="nv-button" type="button">保存到资产库</button>
      </div>
    </section>
  </div>
</template>

<script setup name="to3D">
import { Search } from "@element-plus/icons-vue";
import { ref, onMounted } from "vue";
import { getAccessToken } from "@/utils/token.js";
import { useRouter } from "vue-router";
import axios from "axios";
import message from "@/utils/Message";
import * as THREE from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";

const router = useRouter();
const imageFile = ref(null);
const imageUrl = ref("");
const base64Img = ref("");
const generatedModelUrl = ref("");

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

const container = ref(null);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 1000);
camera.position.set(0, 0, 4);

const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
renderer.setSize(650, 550);
renderer.setClearColor(0x080808, 1);

const gltfLoader = new GLTFLoader();
const isButtonDisabled = ref(false);

const addLights = () => {
  scene.children
    .filter((child) => child.isLight)
    .forEach((child) => scene.remove(child));
  const keyLight = new THREE.DirectionalLight(0xffffff, 2);
  keyLight.position.set(0, 1, 4);
  scene.add(keyLight);
  const fillLight = new THREE.DirectionalLight(0x76b900, 1.2);
  fillLight.position.set(4, 2, -2);
  scene.add(fillLight);
};

const onSubmit = async () => {
  const token = getAccessToken();
  if (token == null) {
    message.error("登录失效，请重新登录");
    router.push("/interface");
    return;
  }
  if (!base64Img.value) {
    message.error("请先上传图片");
    return;
  }

  scene.children
    .filter((child) => !child.isLight)
    .forEach((child) => scene.remove(child));
  addLights();

  isButtonDisabled.value = true;
  try {
    const response = await axios.post(
      "http://posq7ejo.dongtaiyuming.net/to3D",
      { input_img: base64Img.value },
      { headers: { Authorization: `Bearer ${token}` } }
    );
    generatedModelUrl.value = response.data;
    gltfLoader.load(response.data, (gltf) => {
      scene.add(gltf.scene);
    });
  } catch (error) {
    console.error("Error occurred while fetching 3D model:", error);
    message.error("获取 3D 模型失败，请稍后重试");
  } finally {
    isButtonDisabled.value = false;
  }
};

const animate = () => {
  requestAnimationFrame(animate);
  renderer.render(scene, camera);
};

const controls = new OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.update();

onMounted(() => {
  addLights();
  container.value.appendChild(renderer.domElement);
  animate();
});

const downloadModel = () => {
  if (!generatedModelUrl.value) {
    message.error("请先生成模型");
    return;
  }
  const link = document.createElement("a");
  link.href = generatedModelUrl.value;
  link.download = "model.glb";
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
};

const input1 = ref("");
const value = ref("GLB");
const lists = [
  { value: "GLB", label: "GLB" },
  { value: "OBJ", label: "OBJ" },
];
</script>

<style scoped lang="scss">
.three-page {
  display: grid;
  grid-template-columns: minmax(420px, 0.88fr) minmax(0, 1.12fr);
  gap: 24px;
  min-height: calc(100vh - 156px);
}

.input-panel,
.model-viewer {
  padding: 26px;
}

.section-head p:last-child {
  margin-top: 12px;
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}

.upload-zone {
  display: grid;
  place-items: center;
  min-height: 300px;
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
  min-height: 300px;
}

.image-preview {
  width: 100%;
  height: 300px;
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

.model-options {
  display: grid;
  grid-template-columns: 1fr 150px;
  gap: 14px;
}

.spec-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin: 24px 0;
}

.spec-grid div {
  padding: 16px;
  background: #0d0d0d;
  border: 1px solid var(--color-border-soft);
}

.spec-grid strong,
.spec-grid span {
  display: block;
}

.spec-grid strong {
  color: var(--color-accent);
}

.spec-grid span {
  margin-top: 8px;
  color: var(--color-muted);
  font-size: 13px;
}

.generate-button {
  width: 100%;
}

.model-viewer {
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

.viewer-frame {
  display: grid;
  place-items: center;
  flex: 1;
  min-height: 560px;
  margin: 28px 0 22px;
  overflow: hidden;
  background:
    linear-gradient(90deg, rgba(255, 255, 255, 0.04) 1px, transparent 1px),
    linear-gradient(180deg, rgba(255, 255, 255, 0.04) 1px, transparent 1px),
    #080808;
  background-size: 30px 30px;
  border: 1px solid var(--color-border-soft);
}

.result-actions button {
  flex: 1;
}

@media (max-width: 1160px) {
  .three-page {
    grid-template-columns: 1fr;
  }
}
</style>
