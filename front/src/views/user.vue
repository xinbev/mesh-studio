<template>
  <div class="workspace nv-page">
    <aside class="sidebar">
      <button class="brand" type="button" @click="router.push('/')">
        <span class="brand-mark"></span>
        <span>
          <strong>AI STUDIO</strong>
          <small>PERFORMANCE CONSOLE</small>
        </span>
      </button>

      <div class="nav-section-label">创作入口</div>
      <nav class="nav-list" aria-label="主导航">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" active-class="active">
          <span class="nav-code">{{ item.code }}</span>
          <span class="nav-copy">
            <strong>{{ item.label }}</strong>
            <small>{{ item.desc }}</small>
          </span>
        </RouterLink>
      </nav>

      <div class="sidebar-status nv-panel">
        <div class="status-top">
          <span class="nv-status active">ONLINE</span>
          <strong>REMOTE GPU</strong>
        </div>
        <p>生成服务连接远程 AI 接口。结果可下载、保存并复用到资产库。</p>
      </div>
    </aside>

    <section class="main-shell">
      <header class="topbar">
        <div>
          <p class="nv-kicker">CREATION CONSOLE</p>
          <h1>{{ routeTitle }}</h1>
          <p class="route-desc">{{ routeDesc }}</p>
        </div>
        <div class="topbar-metrics" aria-label="工作台状态">
          <div>
            <span>QUEUE</span>
            <strong>READY</strong>
          </div>
          <div>
            <span>MODE</span>
            <strong>FAST</strong>
          </div>
        </div>
        <div class="account">
          <button class="account-button" type="button" @click="displayInfo">
            <span class="avatar">U</span>
            <span>创作者账户</span>
          </button>
          <div class="account-popover nv-panel" v-show="isDisplay">
            <div class="account-head">
              <strong>用户名12456</strong>
              <span class="nv-status active">FREE</span>
            </div>
            <button type="button" @click="router.push('/user/set')">账户设置</button>
            <button type="button">我的资料</button>
            <button type="button" @click="logout">退出登录</button>
          </div>
        </div>
      </header>

      <main class="content-panel">
        <router-view></router-view>
      </main>
    </section>
  </div>
</template>

<script setup>
import { useRoute, useRouter } from "vue-router";
import { computed, ref } from "vue";

const router = useRouter();
const route = useRoute();
const isDisplay = ref(false);

const navItems = [
  { path: "/user/myAssets", label: "我的资产", code: "LIB", desc: "浏览与复用" },
  { path: "/user/text2img", label: "文生图", code: "TXT", desc: "从文本生成" },
  { path: "/user/img2img", label: "图生图", code: "IMG", desc: "参考图重绘" },
  { path: "/user/to3D", label: "转 3D", code: "3D", desc: "图片建模" },
  { path: "/user/animation", label: "动画", code: "ANI", desc: "动态预览" },
  { path: "/user/module", label: "模型", code: "MDL", desc: "3D 资产库" },
  { path: "/user/set", label: "设置", code: "SET", desc: "账户偏好" },
];

const titleMap = {
  myAssets: "资产库",
  text2img: "文生图生成",
  img2img: "图生图重绘",
  to3D: "图片转 3D",
  animation: "动画生成",
  module: "模型资产",
  set: "账户设置",
};

const routeTitle = computed(() => titleMap[route.name] || "创作工作台");
const routeDesc = computed(() => navItems.find((item) => item.path === route.path)?.desc || "高性能 AI 创作流程");

const displayInfo = () => {
  isDisplay.value = !isDisplay.value;
};

const logout = () => {
  router.push("/interface");
};
</script>

<style scoped lang="scss">
.workspace {
  display: grid;
  grid-template-columns: 304px minmax(0, 1fr);
  min-height: 100vh;
  background:
    radial-gradient(circle at 78% 0%, rgba(118, 185, 0, 0.09), transparent 34%),
    linear-gradient(90deg, rgba(255, 255, 255, 0.025) 1px, transparent 1px),
    linear-gradient(180deg, rgba(255, 255, 255, 0.02) 1px, transparent 1px),
    var(--color-bg);
  background-size: auto, 48px 48px, 48px 48px, auto;
}

.sidebar {
  position: sticky;
  top: 0;
  display: flex;
  flex-direction: column;
  height: 100vh;
  padding: 28px 20px;
  background: linear-gradient(180deg, #070707 0%, #020202 100%);
  border-right: 1px solid var(--color-border-soft);
  box-shadow: 12px 0 42px rgba(0, 0, 0, 0.32);
}

.brand,
.account-button,
.account-popover button {
  color: var(--color-text);
  background: transparent;
  border: none;
  cursor: pointer;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 34px;
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-align: left;
}

.brand span:last-child {
  display: grid;
  gap: 4px;
}

.brand small {
  color: var(--color-muted-2);
  font-size: 10px;
  letter-spacing: 0.14em;
}

.brand-mark {
  width: 32px;
  height: 18px;
  background: var(--color-accent);
  clip-path: polygon(0 0, 100% 0, 82% 100%, 0 100%);
}

.nav-list {
  display: grid;
  gap: 6px;
}

.nav-section-label {
  margin-bottom: 12px;
  color: var(--color-muted-2);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.nav-list a {
  display: grid;
  grid-template-columns: 48px 1fr;
  align-items: center;
  min-height: 58px;
  padding: 0 12px 0 10px;
  color: var(--color-muted);
  border: 1px solid transparent;
  border-radius: 2px;
  font-size: 14px;
  font-weight: 700;
}

.nav-list a:hover {
  color: var(--color-text);
  border-color: #3a3a3a;
  background: rgba(255, 255, 255, 0.025);
}

.nav-list a.active {
  color: var(--color-text);
  border-color: var(--color-accent);
  background: linear-gradient(90deg, rgba(118, 185, 0, 0.14), rgba(255, 255, 255, 0.02));
  box-shadow: var(--shadow-accent);
}

.nav-code {
  color: var(--color-accent);
  font-size: 12px;
  letter-spacing: 0.1em;
}

.nav-copy {
  display: grid;
  gap: 4px;
}

.nav-copy strong {
  font-size: 14px;
}

.nav-copy small {
  color: var(--color-muted-2);
  font-size: 12px;
  font-weight: 400;
}

.sidebar-status {
  margin-top: auto;
  padding: 18px;
}

.status-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.status-top strong {
  color: var(--color-muted);
  font-size: 12px;
  letter-spacing: 0.1em;
}

.sidebar-status p {
  margin-top: 12px;
  color: var(--color-muted);
  font-size: 13px;
  line-height: 1.6;
}

.main-shell {
  min-width: 0;
  background: var(--color-bg);
}

.topbar {
  position: sticky;
  top: 0;
  z-index: 8;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 92px;
  padding: 0 40px;
  background: rgba(0, 0, 0, 0.9);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--color-border-soft);
}

.topbar h1 {
  margin-top: 6px;
  font-size: 24px;
  font-weight: 700;
  letter-spacing: -0.02em;
}

.route-desc {
  margin-top: 4px;
  color: var(--color-muted-2);
  font-size: 13px;
}

.topbar-metrics {
  display: flex;
  gap: 1px;
  margin-left: auto;
  margin-right: 22px;
  border: 1px solid var(--color-border-soft);
  background: var(--color-border-soft);
}

.topbar-metrics div {
  display: grid;
  gap: 4px;
  min-width: 92px;
  padding: 10px 14px;
  background: #090909;
}

.topbar-metrics span {
  color: var(--color-muted-2);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.12em;
}

.topbar-metrics strong {
  color: var(--color-accent-light);
  font-size: 13px;
}

.account {
  position: relative;
}

.account-button {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  min-height: 44px;
  padding: 0 12px;
  border: 1px solid var(--color-border-soft);
  border-radius: 2px;
  color: var(--color-muted);
  font-weight: 700;
}

.account-button:hover {
  color: var(--color-text);
  border-color: var(--color-accent);
}

.avatar {
  display: grid;
  place-items: center;
  width: 28px;
  height: 28px;
  color: var(--color-text-dark);
  background: var(--color-accent);
  font-size: 13px;
  font-weight: 700;
}

.account-popover {
  position: absolute;
  top: calc(100% + 10px);
  right: 0;
  width: 240px;
  padding: 14px;
}

.account-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 14px;
  margin-bottom: 8px;
  border-bottom: 1px solid var(--color-border-soft);
}

.account-popover button {
  width: 100%;
  min-height: 38px;
  padding: 0 8px;
  text-align: left;
  color: var(--color-muted);
}

.account-popover button:hover {
  color: var(--color-text);
  background: #101010;
}

.content-panel {
  min-height: calc(100vh - 92px);
  padding: 30px 40px 40px;
}

@media (max-width: 1000px) {
  .workspace {
    grid-template-columns: 1fr;
  }

  .sidebar {
    position: relative;
    height: auto;
  }

  .nav-list {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
</style>
