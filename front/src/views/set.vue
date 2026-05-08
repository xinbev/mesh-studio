<template>
  <div class="settings-page">
    <section class="settings-header nv-panel">
      <div>
        <p class="nv-kicker">ACCOUNT SETTINGS</p>
        <h2 class="nv-section-title">账户设置</h2>
        <p>管理创作者资料、邮箱和登录凭证。当前页面保留原有输入逻辑，可继续接入后端保存接口。</p>
      </div>
      <button class="nv-button" type="button">保存更改</button>
    </section>

    <section class="settings-grid">
      <article class="profile-card nv-panel">
        <div class="avatar-large">U</div>
        <div>
          <h3>创作者账户</h3>
          <p>免费版账户</p>
        </div>
        <input type="file" class="file-input" id="fileUpload" />
        <label for="fileUpload" class="nv-button secondary upload-button">更换头像</label>
      </article>

      <article class="form-card nv-panel">
        <label>
          <span class="nv-label">昵称</span>
          <input class="nv-input" type="text" @focus="dispNameTip" @blur="closeNameTip" placeholder="输入昵称" />
          <small v-show="tipName">建议使用 2-16 个字符，便于资产归属展示。</small>
        </label>

        <label>
          <span class="nv-label">邮箱</span>
          <input class="nv-input" type="text" @focus="dispEmailTip" @blur="closeEmailTip" placeholder="注册时使用的邮箱地址" />
          <small v-show="tipEmail">请输入有效邮箱地址，用于找回账户。</small>
        </label>

        <label>
          <span class="nv-label">修改密码</span>
          <input class="nv-input" type="password" @focus="dispPasswdTip" @blur="closePasswdTip" placeholder="输入新密码" />
          <small v-show="tipPasswd">建议使用至少 8 位字符，包含数字和字母。</small>
        </label>
      </article>
    </section>
  </div>
</template>

<script setup>
import { ref } from "vue";

const tipName = ref(false);
const tipEmail = ref(false);
const tipPasswd = ref(false);

const dispNameTip = () => {
  tipName.value = true;
};
const closeNameTip = () => {
  tipName.value = false;
};
const dispEmailTip = () => {
  tipEmail.value = true;
};
const closeEmailTip = () => {
  tipEmail.value = false;
};
const dispPasswdTip = () => {
  tipPasswd.value = true;
};
const closePasswdTip = () => {
  tipPasswd.value = false;
};
</script>

<style lang="scss" scoped>
.settings-page {
  display: grid;
  gap: 24px;
}

.settings-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 24px;
  padding: 28px;
}

.settings-header p:last-child {
  max-width: 680px;
  margin-top: 12px;
  color: var(--color-muted);
  font-size: 14px;
  line-height: 1.6;
}

.settings-grid {
  display: grid;
  grid-template-columns: 340px minmax(0, 1fr);
  gap: 24px;
}

.profile-card,
.form-card {
  padding: 28px;
}

.profile-card {
  display: flex;
  flex-direction: column;
  gap: 22px;
  align-items: flex-start;
}

.avatar-large {
  display: grid;
  place-items: center;
  width: 96px;
  height: 96px;
  color: var(--color-text-dark);
  background: var(--color-accent);
  font-size: 38px;
  font-weight: 700;
}

.profile-card h3 {
  font-size: 20px;
}

.profile-card p {
  margin-top: 8px;
  color: var(--color-muted);
}

.file-input {
  display: none;
}

.upload-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.form-card {
  display: grid;
  gap: 26px;
}

.form-card small {
  display: block;
  margin-top: 8px;
  color: var(--color-accent-light);
  font-size: 13px;
}

@media (max-width: 900px) {
  .settings-header,
  .settings-grid {
    grid-template-columns: 1fr;
    align-items: stretch;
  }

  .settings-header {
    flex-direction: column;
  }
}
</style>
