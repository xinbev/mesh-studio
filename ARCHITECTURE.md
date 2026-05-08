# Architecture

English | [简体中文](ARCHITECTURE.zh-CN.md)

## Overview

AI Creation Tool is organized as a lightweight full-stack application with a Vue frontend and a FastAPI backend. The frontend focuses on user experience and creative workflows. The backend handles authentication, request orchestration, and integration with external AI services.

```text
Browser
  │
  ▼
Vue 3 Frontend
  │  Axios
  ▼
FastAPI Backend
  ├── Authentication and user state
  ├── Generation request orchestration
  ├── Database access through SQLAlchemy
  ├── Stable Diffusion WebUI-compatible API adapter
  ├── 3D generation integration
  └── Aliyun OSS asset upload integration
```

## Frontend Architecture

The frontend lives in `front/` and is built with Vue 3 and Vite.

```text
front/src/
├── assets/          # Fonts, images, global Sass design tokens
├── components/      # Reusable Vue components and home sections
├── router/          # Application route definitions
├── utils/           # Request wrapper, token store, message utility
└── views/           # Page-level route components
```

### Key Pages

| File | Responsibility |
| --- | --- |
| `views/Home.vue` | Landing page composition. |
| `components/interface_email.vue` | Login page. |
| `views/user.vue` | Authenticated creative console shell. |
| `views/text2img.vue` | Text-to-image workflow. |
| `views/img2img.vue` | Image-to-image workflow. |
| `views/to3D.vue` | Image-to-3D workflow and model viewer. |
| `views/animation.vue` | Animation preview workflow. |
| `views/myAssets.vue` | Image asset library. |
| `views/module.vue` | Model asset library. |
| `views/set.vue` | Account settings. |

### Design System

Global visual tokens are defined in:

```text
front/src/assets/base.scss
```

The UI uses a restrained black, white, and green visual language inspired by high-performance AI tooling. The accent color is used for active states, borders, and operational signals rather than large filled surfaces.

## Backend Architecture

The backend lives in `server/` and is built with FastAPI.

```text
server/
├── main.py              # FastAPI application and route registration
├── config.py            # Environment-backed runtime configuration
├── gradio_app2.py       # 3D generation integration
├── api/
│   └── api.py           # Stable Diffusion WebUI-compatible adapter
├── db/
│   ├── datebase.py      # SQLAlchemy table definitions
│   └── models.py        # Pydantic request models
└── manager/
    └── reqq.py          # Business logic, auth, generation queue helpers
```

## Request Flow

### Login

```text
Login Form
  ▼
POST /token
  ▼
authenticate_user()
  ▼
JWT access token
  ▼
Frontend token store
```

### Text-to-Image

```text
Text-to-image page
  ▼
POST /txt2img with Bearer token
  ▼
manager.reqq.test_txt2img()
  ▼
api.api.txt2img()
  ▼
Stable Diffusion WebUI-compatible service
  ▼
Generated image returned to frontend
```

### Image-to-Image

```text
Image-to-image page
  ▼
Upload reference image as base64
  ▼
POST /img2img with Bearer token
  ▼
Backend routes request by selected style
  ▼
Generated result returned to frontend
```

### Image-to-3D

```text
Image-to-3D page
  ▼
POST /to3D with Bearer token
  ▼
gradio_app2.generate()
  ▼
3D model URL returned
  ▼
Frontend loads model with Three.js GLTFLoader
```

## Configuration

Runtime configuration is loaded from environment variables in `server/config.py`.

Important values:

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | SQLAlchemy database connection string. |
| `SECRET_KEY` | JWT signing secret. |
| `JWT_ALGORITHM` | JWT algorithm. |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token lifetime. |
| `OSS_ACCESS_KEY_ID` | Aliyun OSS access key ID. |
| `OSS_ACCESS_KEY_SECRET` | Aliyun OSS access key secret. |
| `OSS_ENDPOINT` | Aliyun OSS endpoint. |
| `OSS_BUCKET_NAME` | Aliyun OSS bucket name. |
| `SD_WEBUI_URL` | External AI generation service base URL. |

## Production Considerations

- Replace permissive CORS settings before deploying publicly.
- Use a production database instead of local SQLite.
- Store secrets in the deployment platform secret manager.
- Add migration tooling if database schema changes frequently.
- Move large media files to object storage or a CDN.
- Add route guards and token persistence strategy on the frontend if persistent login is required.
- Split large frontend chunks if first-load performance becomes a priority.
