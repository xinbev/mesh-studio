# Usage Guide

English | [简体中文](USAGE.zh-CN.md)

This guide explains how to install, configure, run, and use the AI Creation Tool locally.

## 1. Local Development Setup

### Frontend

Install dependencies:

```bash
npm --prefix front install
```

Start the development server:

```bash
npm run dev
```

Open:

```text
http://localhost:5173/
```

### Backend

Create and activate a Python virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

Install backend dependencies:

```bash
pip install -r server/requirements.txt
```

Start the backend:

```bash
npm run dev:server
```

Open:

```text
http://127.0.0.1:5001/
```

## 2. Environment Configuration

Copy the environment template:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Recommended local values:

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

Do not commit `.env` to GitHub.

## 3. User Registration and Login

The backend exposes a registration endpoint:

```text
POST /register
```

Required fields:

| Field | Description |
| --- | --- |
| `account` | Unique account identifier. |
| `password` | Password that will be hashed by bcrypt. |
| `name` | Display/login name used by the current login logic. |

Example using PowerShell:

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:5001/register" `
  -Body @{ account="demo001"; password="123456"; name="demo" }
```

Then login from the frontend with:

```text
USERNAME: demo
PASSWORD: 123456
```

## 4. Product Workflows

### Text-to-Image

Path:

```text
/user/text2img
```

Workflow:

1. Enter a positive prompt.
2. Optionally enter a negative prompt.
3. Choose generation steps.
4. Select a style template.
5. Click `开始生成`.
6. Preview, download, or save the generated image.

### Image-to-Image

Path:

```text
/user/img2img
```

Workflow:

1. Upload a reference image.
2. Enter the target visual description.
3. Choose generation steps and a style template.
4. Click `开始重绘`.
5. Preview, download, or save the output.

### Image-to-3D

Path:

```text
/user/to3D
```

Workflow:

1. Upload a clean reference image.
2. Choose output type.
3. Click `开始转换`.
4. Inspect the generated model in the WebGL viewer.
5. Download or save the model asset.

### Animation Preview

Path:

```text
/user/animation
```

Workflow:

1. Upload a subject image.
2. Upload a motion reference image.
3. Enter a motion description.
4. Click `生成动画`.
5. Preview, download, or save the animation.

### Asset Library

Path:

```text
/user/myAssets
```

The asset library displays generated images in fixed-size cards. Images are scaled down using `object-fit: contain` so the grid remains aligned regardless of source image size.

## 5. Common Commands

From the repository root:

```bash
npm run dev
npm run build
npm run preview
npm run dev:server
```

From the frontend directory:

```bash
cd front
npm run dev
npm run build
```

## 6. Troubleshooting

### npm cannot find package.json

Run commands from the repository root or from `front/`.

Correct:

```bash
npm run dev
```

or:

```bash
cd front
npm run dev
```

Incorrect if run from another folder without `package.json`:

```bash
npm run dev
```

### Frontend and backend port conflict

The frontend uses port `5173` and the backend uses `5001`. If either port is occupied, stop the existing process or update the corresponding configuration.

### Login fails

Check the following:

- Backend is running.
- User exists in the database.
- Login username matches the `name` field used during registration.
- Password is correct.
- Frontend request base URL points to the backend you intend to use.

### Generation fails

Check the following:

- Access token is valid.
- External Stable Diffusion service is running.
- API URLs are reachable from the backend.
- Uploaded images are valid base64 images.
- OSS configuration is present if the workflow uploads assets.

## 7. GitHub Upload Checklist

Before pushing to GitHub:

1. Confirm `.env` is not tracked.
2. Confirm `front/node_modules/` is not tracked.
3. Confirm `front/dist/` is not tracked unless you intentionally want to publish built assets.
4. Confirm no real OSS keys or JWT secrets are present in source files.
5. Run `npm run build` to verify the frontend.
6. Review README and screenshots before publishing.
