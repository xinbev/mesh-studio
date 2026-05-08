# 前端

[English](README.md) | 简体中文

这是 AI Creation Tool 的 Vue 3 前端应用。它提供消费级首页、登录页，以及已登录后的创作控制台，覆盖文生图、图生图、图片转 3D、动画预览、资产库、模型库和账户设置等页面。

## 技术栈

- Vue 3
- Vite
- Vue Router
- Element Plus
- Sass
- Three.js
- Axios

## 开发

在当前目录安装依赖：

```bash
npm install
```

启动开发服务器：

```bash
npm run dev
```

前端默认运行在：

```text
http://localhost:5173/
```

## 构建

```bash
npm run build
```

生产构建产物输出到：

```text
front/dist/
```

## 说明

- 仓库根目录也提供了脚本，例如 `npm run dev` 和 `npm run build`。
- 前端请求封装位于 `src/utils/Request.js`。
- 全局视觉变量和共享 UI 样式位于 `src/assets/base.scss`。
- 路由定义位于 `src/router/index.js`。
