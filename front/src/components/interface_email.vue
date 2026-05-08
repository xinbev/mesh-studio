<template>
  <div class="login-page nv-page">
    <header class="login-header">
      <button class="brand" type="button" @click="router.push('/')">
        <span class="brand-mark"></span>
        <span>AI PERFORMANCE STUDIO</span>
      </button>
      <button class="header-link" type="button" @click="router.push('/user')">进入演示工作台</button>
    </header>

    <main class="login-shell">
      <section class="login-copy">
        <p class="nv-kicker">SECURE CREATOR ACCESS</p>
        <h1 class="nv-title-xl">高性能 AI 创作控制台</h1>
        <p class="nv-body">
          使用提示词、参考图像和风格参数快速生成图片、3D 资产与动画内容。界面为消费者级创作流程优化，保留专业级控制能力。
        </p>
        <div class="signal-grid" aria-label="平台能力">
          <div>
            <strong>TXT2IMG</strong>
            <span>提示词生成</span>
          </div>
          <div>
            <strong>IMG2IMG</strong>
            <span>参考图重绘</span>
          </div>
          <div>
            <strong>3D</strong>
            <span>模型转换</span>
          </div>
        </div>
      </section>

      <section class="login-card nv-panel" aria-label="登录表单">
        <div class="card-head">
          <p class="nv-kicker">ACCOUNT</p>
          <h2 class="nv-section-title">登录账户</h2>
          <p>请输入数据库用户 name 与对应密码。</p>
        </div>

        <form @submit.prevent="handleSubmit" class="login-form">
          <label>
            <span class="nv-label">用户名</span>
            <input class="nv-input" type="text" v-model="username" autocomplete="username" placeholder="输入用户名" />
          </label>
          <label>
            <span class="nv-label">密码</span>
            <input class="nv-input" type="password" v-model="password" autocomplete="current-password" placeholder="输入密码" />
          </label>

          <div class="form-row">
            <button class="text-link" type="button" @click="forget">忘记密码</button>
            <span class="nv-status active">TOKEN LOGIN</span>
          </div>

          <button class="nv-button submit" type="submit">进入创作工作台</button>
        </form>

        <div class="register-note">
          <span>没有账户？</span>
          <span>请先通过后端 /register 创建账号，登录时使用 name 字段。</span>
        </div>
      </section>
    </main>
  </div>
</template>

<script setup>
import { ref, getCurrentInstance } from "vue";
import { useRouter } from "vue-router";
import { setAccessToken } from "@/utils/token.js";
import message from "@/utils/Message";

const { proxy } = getCurrentInstance();
const router = useRouter();

const api = {
  login: "/token",
};

const username = ref("");
const password = ref("");

const forget = () => {
  router.push("/forget-passwd");
};

const handleSubmit = async () => {
  if (!username.value || !password.value) {
    message.error("请输入用户名和密码");
    return;
  }

  const result = await proxy.Request({
    url: api.login,
    params: {
      username: username.value,
      password: password.value,
    },
  });

  if (!result) {
    return;
  }

  setAccessToken(result.access_token);
  message.success("登录成功");
  router.push("/user");
};
</script>

<style lang="scss" scoped>
.login-page {
  position: relative;
  min-height: 100vh;
  overflow: hidden;
}

.login-page::before {
  content: "";
  position: absolute;
  inset: 0;
  background:
    linear-gradient(90deg, rgba(255, 255, 255, 0.035) 1px, transparent 1px),
    linear-gradient(180deg, rgba(255, 255, 255, 0.035) 1px, transparent 1px);
  background-size: 72px 72px;
  mask-image: linear-gradient(90deg, #000 0%, transparent 74%);
  pointer-events: none;
}

.login-header {
  position: relative;
  z-index: 2;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 82px;
  padding: 0 48px;
  border-bottom: 1px solid var(--color-border-soft);
}

.brand,
.header-link,
.text-link {
  color: var(--color-text);
  background: transparent;
  border: none;
  cursor: pointer;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.12em;
}

.brand-mark {
  width: 34px;
  height: 18px;
  background: var(--color-accent);
  clip-path: polygon(0 0, 100% 0, 82% 100%, 0 100%);
}

.header-link,
.text-link {
  color: var(--color-muted);
  font-size: 14px;
  font-weight: 700;
  border-bottom: 2px solid var(--color-accent);
}

.header-link:hover,
.text-link:hover {
  color: var(--color-hover);
  border-color: var(--color-hover);
}

.login-shell {
  position: relative;
  z-index: 1;
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) 440px;
  gap: 72px;
  align-items: center;
  min-height: calc(100vh - 82px);
  padding: 64px 72px;
}

.login-copy {
  max-width: 820px;
}

.login-copy h1 {
  margin: 24px 0;
}

.login-copy .nv-body {
  max-width: 620px;
}

.signal-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1px;
  max-width: 620px;
  margin-top: 44px;
  background: var(--color-border-soft);
  border: 1px solid var(--color-border-soft);
}

.signal-grid div {
  padding: 20px;
  background: #090909;
}

.signal-grid strong,
.signal-grid span {
  display: block;
}

.signal-grid strong {
  color: var(--color-accent);
  font-size: 18px;
  letter-spacing: 0.04em;
}

.signal-grid span {
  margin-top: 8px;
  color: var(--color-muted);
  font-size: 13px;
}

.login-card {
  padding: 34px;
  border-top: 3px solid var(--color-accent);
}

.card-head p:last-child {
  margin-top: 12px;
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}

.login-form {
  display: grid;
  gap: 22px;
  margin-top: 34px;
}

.form-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.submit {
  width: 100%;
  margin-top: 4px;
}

.register-note {
  display: grid;
  gap: 8px;
  margin-top: 28px;
  padding-top: 22px;
  border-top: 1px solid var(--color-border-soft);
  color: var(--color-muted-2);
  font-size: 13px;
  line-height: 1.6;
}

.register-note span:first-child {
  color: var(--color-text);
  font-weight: 700;
}

@media (max-width: 980px) {
  .login-header {
    padding: 0 24px;
  }

  .login-shell {
    grid-template-columns: 1fr;
    padding: 40px 24px;
  }

  .signal-grid {
    grid-template-columns: 1fr;
  }
}
</style>
