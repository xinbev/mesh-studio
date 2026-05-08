# AI Creation Tool

[English](README.md) | 简体中文

AI Creation Tool 是一个全栈 AI 视觉创作平台，覆盖文生图、图生图、图片转 3D、动画预览与资产管理等创作流程。项目由 Vue 3 消费级创作控制台和 FastAPI 后端组成，后端负责认证、生成请求编排、模型转换以及资产存储相关能力。

界面围绕高性能创作流程设计：输入提示词或参考图，选择生成参数，生成结果，预览输出，然后下载或保存为可复用资产。

## 项目亮点

- 消费级 AI 创作控制台，采用高对比、工业化的视觉系统。
- 文生图与图生图流程，支持提示词、风格模板和生成步数控制。
- 图片转 3D 流程，基于 Three.js 提供 WebGL 模型预览。
- 静态图与动作参考图驱动的动画预览流程。
- 图片资产库和模型资产库，用于浏览和管理生成结果。
- FastAPI 后端，支持 Token 登录、请求路由和数据库模型。
- 根目录提供统一 npm 脚本，降低启动和构建成本。

## 技术栈

| 模块 | 技术 |
| --- | --- |
| 前端 | Vue 3, Vite, Vue Router, Element Plus, Sass |
| 3D 预览 | Three.js, GLTFLoader, OrbitControls |
| HTTP 客户端 | Axios |
| 后端 | Python, FastAPI, SQLAlchemy |
| 认证 | OAuth2 Password Flow, JWT |
| 存储集成 | 阿里云 OSS |
| AI 服务集成 | Stable Diffusion WebUI 兼容接口, 3D 生成服务接入点 |

## 仓库结构

```text
.
├── front/                  # Vue 3 前端应用
│   ├── src/                # 前端源码
│   │   ├── assets/         # 图片、字体、全局样式
│   │   ├── components/     # 可复用 Vue 组件
│   │   ├── router/         # Vue Router 配置
│   │   ├── utils/          # 请求、Token、消息工具
│   │   └── views/          # 页面级 Vue 视图
│   ├── public/             # 静态公共资源
│   ├── photo/              # 风格和模板图片资源
│   ├── package.json        # 前端依赖和脚本
│   └── vite.config.js      # Vite 配置
├── server/                 # FastAPI 后端应用
│   ├── api/                # Stable Diffusion API 适配层
│   ├── db/                 # 数据库模型与 ORM 表定义
│   ├── manager/            # 业务逻辑与生成请求处理
│   ├── config.py           # 后端运行时配置
│   ├── gradio_app2.py      # 3D 生成集成
│   └── main.py             # FastAPI 入口
├── .env.example            # 环境变量模板
├── .gitignore              # Git 忽略规则
├── package.json            # 根目录辅助脚本
└── README.md               # 英文项目说明
```

## 快速开始

### 环境要求

- Node.js 18 或更高版本
- npm 9 或更高版本
- Python 3.10 或更高版本
- 如果需要真实生成能力，需要运行 Stable Diffusion WebUI 兼容服务
- 可选：阿里云 OSS 凭证，用于远程资产上传

### 1. 克隆仓库

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. 配置环境变量

复制环境变量模板并按需填写：

```bash
cp .env.example .env
```

Windows PowerShell：

```powershell
Copy-Item .env.example .env
```

重要变量：

| 变量 | 说明 |
| --- | --- |
| `DATABASE_URL` | SQLAlchemy 数据库地址，默认使用本地 SQLite。 |
| `SECRET_KEY` | JWT 签名密钥，生产环境必须替换。 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access Token 有效期。 |
| `OSS_ACCESS_KEY_ID` | 阿里云 OSS Access Key ID。 |
| `OSS_ACCESS_KEY_SECRET` | 阿里云 OSS Access Key Secret。 |
| `OSS_ENDPOINT` | 阿里云 OSS Endpoint。 |
| `OSS_BUCKET_NAME` | 阿里云 OSS Bucket 名称。 |
| `SD_WEBUI_URL` | Stable Diffusion WebUI 兼容 API 地址。 |

不要把 `.env` 或真实凭证提交到 GitHub。

### 3. 安装前端依赖

在仓库根目录执行：

```bash
npm --prefix front install
```

或进入前端目录：

```bash
cd front
npm install
```

### 4. 启动前端

在仓库根目录执行：

```bash
npm run dev
```

前端默认运行在：

```text
http://localhost:5173/
```

### 5. 启动后端

安装后端依赖：

```bash
pip install -r server/requirements.txt
```

然后运行：

```bash
npm run dev:server
```

或直接运行：

```bash
python server/main.py
```

后端默认运行在：

```text
http://127.0.0.1:5001/
```

## 可用脚本

在仓库根目录执行：

| 命令 | 说明 |
| --- | --- |
| `npm run dev` | 启动前端开发服务器。 |
| `npm run dev:front` | 显式启动前端开发服务器。 |
| `npm run build` | 构建前端生产包。 |
| `npm run preview` | 预览前端生产构建结果。 |
| `npm run dev:server` | 启动 FastAPI 后端。 |

## 前端路由

| 路由 | 说明 |
| --- | --- |
| `/` | 公开首页。 |
| `/interface` | 登录页。 |
| `/user/myAssets` | 资产库。 |
| `/user/text2img` | 文生图创作流程。 |
| `/user/img2img` | 图生图创作流程。 |
| `/user/to3D` | 图片转 3D 和模型预览。 |
| `/user/animation` | 动画预览流程。 |
| `/user/module` | 模型资产库。 |
| `/user/set` | 账户设置。 |

## 后端 API 概览

| 接口 | 方法 | 说明 |
| --- | --- | --- |
| `/` | GET | 健康检查。 |
| `/token` | POST | 登录并生成 Access Token。 |
| `/register` | POST | 注册用户账户。 |
| `/txt2img` | POST | 需要认证的文生图生成。 |
| `/img2img` | POST | 需要认证的图生图生成。 |
| `/to3D` | POST | 需要认证的图片转 3D。 |
| `/user/me` | GET | 获取当前用户信息。 |
| `/user/all-img` | POST | 获取图片资产。 |
| `/user/all-models` | GET | 获取模型资产。 |
| `/progress/{req_id}` | GET | 查询生成进度。 |

## 登录说明

前端登录页会向 `/token` 提交凭证。后端使用 FastAPI 的 `OAuth2PasswordRequestForm`，因此凭证以表单形式提交。

当前后端用户查询逻辑使用 `name` 字段作为登录用户名。通过 `/register` 注册后，登录时使用：

```text
USERNAME = name
PASSWORD = password
```

## 构建

在仓库根目录构建前端：

```bash
npm run build
```

生产构建产物输出到：

```text
front/dist/
```

## 安全说明

- 不要提交 `.env`、API Key、OSS 凭证、JWT 密钥或数据库文件。
- 如果凭证曾经被提交或公开分享过，请立即轮换。
- 部署前必须替换默认 `SECRET_KEY`。
- 生产环境部署前请检查 `server/main.py` 中的 CORS 配置。
- 实际 AI 服务地址应通过环境变量或部署配置管理。
- 如果项目曾经包含硬编码凭证，公开仓库前请轮换相关密钥。

## 开发状态

本项目是一个 AI 视觉创作产品的全栈原型。前端已经整理为较完整的创作控制台，后端包含 API 结构和外部服务接入点。生产部署前应验证外部模型服务、OSS 配置和数据库迁移方案。

## 许可证

发布仓库前请补充合适的许可证。如果这是私有或课程项目，请在此说明使用限制。
