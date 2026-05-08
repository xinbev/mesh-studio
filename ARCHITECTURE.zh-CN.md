# 架构说明

[English](ARCHITECTURE.md) | 简体中文

## 概览

AI Creation Tool 是一个轻量级全栈应用，由 Vue 前端和 FastAPI 后端组成。前端关注用户体验和创作流程，后端负责认证、请求编排以及外部 AI 服务集成。

```text
Browser
  │
  ▼
Vue 3 Frontend
  │  Axios
  ▼
FastAPI Backend
  ├── 用户认证与用户状态
  ├── 生成请求编排
  ├── 基于 SQLAlchemy 的数据库访问
  ├── Stable Diffusion WebUI 兼容 API 适配
  ├── 3D 生成集成
  └── 阿里云 OSS 资产上传集成
```

## 前端架构

前端位于 `front/`，基于 Vue 3 和 Vite 构建。

```text
front/src/
├── assets/          # 字体、图片、全局 Sass 设计变量
├── components/      # 可复用 Vue 组件和首页区块
├── router/          # 应用路由定义
├── utils/           # 请求封装、Token 存储、消息工具
└── views/           # 页面级路由组件
```

### 核心页面

| 文件 | 职责 |
| --- | --- |
| `views/Home.vue` | 首页组合。 |
| `components/interface_email.vue` | 登录页。 |
| `views/user.vue` | 已登录创作控制台外壳。 |
| `views/text2img.vue` | 文生图流程。 |
| `views/img2img.vue` | 图生图流程。 |
| `views/to3D.vue` | 图片转 3D 流程和模型查看器。 |
| `views/animation.vue` | 动画预览流程。 |
| `views/myAssets.vue` | 图片资产库。 |
| `views/module.vue` | 模型资产库。 |
| `views/set.vue` | 账户设置。 |

### 设计系统

全局视觉变量定义在：

```text
front/src/assets/base.scss
```

界面采用黑、白、绿色为核心的克制视觉语言，强调高性能 AI 工具感。绿色强调色主要用于激活状态、边框和操作信号，而不是大面积填充。

## 后端架构

后端位于 `server/`，基于 FastAPI 构建。

```text
server/
├── main.py              # FastAPI 应用和路由注册
├── config.py            # 基于环境变量的运行配置
├── gradio_app2.py       # 3D 生成集成
├── api/
│   └── api.py           # Stable Diffusion WebUI 兼容接口适配层
├── db/
│   ├── datebase.py      # SQLAlchemy 表定义
│   └── models.py        # Pydantic 请求模型
└── manager/
    └── reqq.py          # 业务逻辑、认证、生成队列辅助逻辑
```

## 请求流程

### 登录

```text
登录表单
  ▼
POST /token
  ▼
authenticate_user()
  ▼
JWT access token
  ▼
前端 Token 存储
```

### 文生图

```text
文生图页面
  ▼
携带 Bearer Token 请求 POST /txt2img
  ▼
manager.reqq.test_txt2img()
  ▼
api.api.txt2img()
  ▼
Stable Diffusion WebUI 兼容服务
  ▼
生成图片返回前端
```

### 图生图

```text
图生图页面
  ▼
上传 base64 参考图
  ▼
携带 Bearer Token 请求 POST /img2img
  ▼
后端根据选择的风格路由请求
  ▼
生成结果返回前端
```

### 图片转 3D

```text
图片转 3D 页面
  ▼
携带 Bearer Token 请求 POST /to3D
  ▼
gradio_app2.generate()
  ▼
返回 3D 模型 URL
  ▼
前端使用 Three.js GLTFLoader 加载模型
```

## 配置

运行时配置由 `server/config.py` 从环境变量读取。

重要变量：

| 变量 | 用途 |
| --- | --- |
| `DATABASE_URL` | SQLAlchemy 数据库连接字符串。 |
| `SECRET_KEY` | JWT 签名密钥。 |
| `JWT_ALGORITHM` | JWT 算法。 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token 有效期。 |
| `OSS_ACCESS_KEY_ID` | 阿里云 OSS Access Key ID。 |
| `OSS_ACCESS_KEY_SECRET` | 阿里云 OSS Access Key Secret。 |
| `OSS_ENDPOINT` | 阿里云 OSS Endpoint。 |
| `OSS_BUCKET_NAME` | 阿里云 OSS Bucket 名称。 |
| `SD_WEBUI_URL` | 外部 AI 生成服务基础地址。 |

## 生产环境建议

- 公开部署前替换宽松的 CORS 配置。
- 使用生产级数据库替代本地 SQLite。
- 将密钥存储在部署平台的 Secret Manager 中。
- 如果数据库结构频繁变化，加入迁移工具。
- 将大体积媒体文件迁移到对象存储或 CDN。
- 如需持久登录，在前端加入路由守卫和 Token 持久化策略。
- 如果首屏性能成为重点，可以拆分大型前端 chunk。
