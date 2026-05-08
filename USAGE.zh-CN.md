# 使用说明

[English](USAGE.md) | 简体中文

本文档说明如何在本地安装、配置、运行和使用 AI Creation Tool。

## 1. 本地开发环境

### 前端

安装依赖：

```bash
npm --prefix front install
```

启动开发服务器：

```bash
npm run dev
```

打开：

```text
http://localhost:5173/
```

### 后端

创建并激活 Python 虚拟环境：

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS 或 Linux：

```bash
source .venv/bin/activate
```

安装后端依赖：

```bash
pip install -r server/requirements.txt
```

启动后端：

```bash
npm run dev:server
```

打开：

```text
http://127.0.0.1:5001/
```

## 2. 环境变量配置

复制环境变量模板：

```bash
cp .env.example .env
```

Windows PowerShell：

```powershell
Copy-Item .env.example .env
```

本地推荐配置：

```env
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=replace-with-a-long-random-secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=90
OSS_ACCESS_KEY_ID=
OSS_ACCESS_KEY_SECRET=
OSS_ENDPOINT=oss-cn-hangzhou.aliyuncs.com
OSS_BUCKET_NAME=
SD_WEBUI_URL=http://127.0.0.1:7861
```

不要把 `.env` 提交到 GitHub。

## 3. 用户注册与登录

后端提供注册接口：

```text
POST /register
```

必填字段：

| 字段 | 说明 |
| --- | --- |
| `account` | 唯一账号标识。 |
| `password` | 密码，后端会使用 bcrypt 哈希。 |
| `name` | 显示名，也是当前登录逻辑使用的用户名。 |

PowerShell 示例：

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:5001/register" `
  -Body @{ account="demo001"; password="123456"; name="demo" }
```

然后在前端登录：

```text
USERNAME: demo
PASSWORD: 123456
```

## 4. 产品流程

### 文生图

路径：

```text
/user/text2img
```

流程：

1. 输入正向提示词。
2. 可选输入反向提示词。
3. 选择生成步数。
4. 选择风格模板。
5. 点击 `开始生成`。
6. 预览、下载或保存生成图片。

### 图生图

路径：

```text
/user/img2img
```

流程：

1. 上传参考图。
2. 输入目标视觉描述。
3. 选择生成步数和风格模板。
4. 点击 `开始重绘`。
5. 预览、下载或保存输出结果。

### 图片转 3D

路径：

```text
/user/to3D
```

流程：

1. 上传清晰参考图。
2. 选择输出类型。
3. 点击 `开始转换`。
4. 在 WebGL 查看器中检查生成模型。
5. 下载或保存模型资产。

### 动画预览

路径：

```text
/user/animation
```

流程：

1. 上传主体图片。
2. 上传动作参考图。
3. 输入动作描述。
4. 点击 `生成动画`。
5. 预览、下载或保存动画。

### 资产库

路径：

```text
/user/myAssets
```

资产库以固定尺寸卡片展示生成图片。图片通过 `object-fit: contain` 等比缩小显示，因此无论原图尺寸如何，网格都能保持整齐。

## 5. 常用命令

在仓库根目录执行：

```bash
npm run dev
npm run build
npm run preview
npm run dev:server
```

在前端目录执行：

```bash
cd front
npm run dev
npm run build
```

## 6. 常见问题

### npm 找不到 package.json

请在仓库根目录或 `front/` 目录运行命令。

正确示例：

```bash
npm run dev
```

或：

```bash
cd front
npm run dev
```

如果在没有 `package.json` 的目录运行 `npm run dev`，会出现该错误。

### 前后端端口冲突

前端使用 `5173`，后端使用 `5001`。如果端口被占用，请停止已有进程或修改对应配置。

### 登录失败

请检查：

- 后端是否已启动。
- 数据库中是否存在用户。
- 登录用户名是否与注册时的 `name` 字段一致。
- 密码是否正确。
- 前端请求地址是否指向你期望的后端服务。

### 生成失败

请检查：

- Access Token 是否有效。
- 外部 Stable Diffusion 服务是否已启动。
- 后端是否能访问对应 API 地址。
- 上传图片是否为有效 base64 图片。
- 如果流程涉及上传资产，OSS 配置是否完整。

## 7. GitHub 上传检查清单

推送到 GitHub 前请确认：

1. `.env` 没有被 Git 跟踪。
2. `front/node_modules/` 没有被 Git 跟踪。
3. `front/dist/` 没有被 Git 跟踪，除非你明确要提交构建产物。
4. 源码中没有真实 OSS Key 或 JWT 密钥。
5. 已运行 `npm run build` 验证前端构建。
6. 发布前检查 README 和项目截图。
