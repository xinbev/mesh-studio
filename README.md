# AI Creation Tool

English | [简体中文](README.zh-CN.md)

A full-stack AI visual creation platform for text-to-image, image-to-image, image-to-3D, animation preview, and asset management workflows. The project combines a Vue 3 consumer-facing creative console with a FastAPI backend that coordinates authentication, image generation requests, model conversion, and asset storage.

The interface is designed around a high-performance creation workflow: input prompt or reference image, choose generation parameters, generate results, preview outputs, then download or save assets for reuse.

## Highlights

- Consumer-grade AI creation console with a high-contrast industrial visual system.
- Text-to-image and image-to-image workflows with prompt, style, and step controls.
- Image-to-3D flow with WebGL model preview powered by Three.js.
- Animation preview workflow for static image and motion reference inputs.
- Asset library and model library pages for browsing generated outputs.
- FastAPI backend with token-based login, request routing, and database models.
- Root-level npm scripts for a cleaner development experience.

## Tech Stack

| Area | Technology |
| --- | --- |
| Frontend | Vue 3, Vite, Vue Router, Element Plus, Sass |
| 3D Preview | Three.js, GLTFLoader, OrbitControls |
| HTTP Client | Axios |
| Backend | Python, FastAPI, SQLAlchemy |
| Auth | OAuth2 password flow, JWT |
| Storage Integration | Aliyun OSS |
| AI Service Integration | Stable Diffusion WebUI-compatible APIs, 3D generation service hooks |

## Repository Structure

```text
.
├── front/                  # Vue 3 frontend application
│   ├── src/                # Frontend source code
│   │   ├── assets/         # Images, fonts, global styles
│   │   ├── components/     # Reusable Vue components
│   │   ├── router/         # Vue Router configuration
│   │   ├── utils/          # Request, token, and message utilities
│   │   └── views/          # Page-level Vue views
│   ├── public/             # Static public assets
│   ├── photo/              # Style/template image assets
│   ├── package.json        # Frontend dependencies and scripts
│   └── vite.config.js      # Vite configuration
├── server/                 # FastAPI backend application
│   ├── api/                # Stable Diffusion API adapter
│   ├── db/                 # Database models and ORM table definitions
│   ├── manager/            # Business logic and generation request handling
│   ├── config.py           # Backend runtime configuration
│   ├── gradio_app2.py      # 3D generation integration
│   └── main.py             # FastAPI entry point
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules
├── package.json            # Root-level helper scripts
└── README.md               # Project overview and setup guide
```

## Getting Started

### Prerequisites

- Node.js 18 or later
- npm 9 or later
- Python 3.10 or later
- A running Stable Diffusion WebUI-compatible service if you want to use real generation endpoints
- Optional: Aliyun OSS credentials for remote asset upload

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <repository-folder>
```

### 2. Configure environment variables

Copy the example environment file and fill in values as needed:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Important variables:

| Variable | Description |
| --- | --- |
| `DATABASE_URL` | SQLAlchemy database URL. Defaults to local SQLite. |
| `SECRET_KEY` | JWT signing secret. Replace it before production use. |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Access token lifetime. |
| `OSS_ACCESS_KEY_ID` | Aliyun OSS access key ID. |
| `OSS_ACCESS_KEY_SECRET` | Aliyun OSS access key secret. |
| `OSS_ENDPOINT` | Aliyun OSS endpoint. |
| `OSS_BUCKET_NAME` | Aliyun OSS bucket name. |
| `SD_WEBUI_URL` | Stable Diffusion WebUI-compatible API base URL. |

Do not commit `.env` or real credentials to GitHub.

### 3. Install frontend dependencies

From the repository root:

```bash
npm --prefix front install
```

Or enter the frontend directory:

```bash
cd front
npm install
```

### 4. Start the frontend

From the repository root:

```bash
npm run dev
```

The frontend runs on:

```text
http://localhost:5173/
```

### 5. Start the backend

Install backend dependencies:

```bash
pip install -r server/requirements.txt
```

Then run:

```bash
npm run dev:server
```

Or directly:

```bash
python server/main.py
```

The backend runs on:

```text
http://127.0.0.1:5001/
```

## Available Scripts

Run from the repository root:

| Command | Description |
| --- | --- |
| `npm run dev` | Start the frontend development server. |
| `npm run dev:front` | Start the frontend development server explicitly. |
| `npm run build` | Build the frontend for production. |
| `npm run preview` | Preview the production frontend build. |
| `npm run dev:server` | Start the FastAPI backend. |

## Frontend Routes

| Route | Description |
| --- | --- |
| `/` | Public landing page. |
| `/interface` | Login page. |
| `/user/myAssets` | Asset library. |
| `/user/text2img` | Text-to-image creation workflow. |
| `/user/img2img` | Image-to-image creation workflow. |
| `/user/to3D` | Image-to-3D workflow and model preview. |
| `/user/animation` | Animation preview workflow. |
| `/user/module` | Model asset library. |
| `/user/set` | Account settings. |

## Backend API Overview

| Endpoint | Method | Description |
| --- | --- | --- |
| `/` | GET | Health check response. |
| `/token` | POST | Login and access token generation. |
| `/register` | POST | Register a user account. |
| `/txt2img` | POST | Authenticated text-to-image generation. |
| `/img2img` | POST | Authenticated image-to-image generation. |
| `/to3D` | POST | Authenticated image-to-3D conversion. |
| `/user/me` | GET | Current user information. |
| `/user/all-img` | POST | Fetch image assets. |
| `/user/all-models` | GET | Fetch model assets. |
| `/progress/{req_id}` | GET | Query generation progress. |

## Authentication Notes

The frontend login page submits credentials to `/token`. The backend uses FastAPI's `OAuth2PasswordRequestForm`, so credentials are expected as form data.

The current backend user lookup uses the `name` field as the login username. When registering through `/register`, login with:

```text
USERNAME = name
PASSWORD = password
```

## Build

Build the frontend from the repository root:

```bash
npm run build
```

Production files are generated under:

```text
front/dist/
```

## Security Notes

- Never commit `.env`, API keys, OSS credentials, JWT secrets, or database files.
- Rotate any credentials that were previously committed or shared publicly.
- Replace the default `SECRET_KEY` before deploying the backend.
- Review CORS settings in `server/main.py` before production deployment.
- Configure the actual AI service URLs through environment variables or deployment-specific configuration.
- If this project was previously shared with hard-coded credentials, rotate those credentials before making the repository public.

## Development Status

This project is a full-stack prototype for an AI visual creation product. The frontend has been reorganized and redesigned into a polished creative console. The backend contains working API structure and integration points, but deployment environments should verify external model services, OSS settings, and database migrations before production use.

## License

Add your preferred license before publishing the repository. If this is a private or academic project, document usage restrictions here.
