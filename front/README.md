# Frontend

English | [简体中文](README.zh-CN.md)

Vue 3 frontend for AI Creation Tool. The app provides the consumer-facing landing page, login page, and authenticated creative console for text-to-image, image-to-image, image-to-3D, animation preview, asset library, model library, and account settings.

## Stack

- Vue 3
- Vite
- Vue Router
- Element Plus
- Sass
- Three.js
- Axios

## Development

Install dependencies from this directory:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend runs on:

```text
http://localhost:5173/
```

## Build

```bash
npm run build
```

The production output is generated in:

```text
front/dist/
```

## Notes

- Root-level scripts are available from the repository root, for example `npm run dev` and `npm run build`.
- The frontend request wrapper is located at `src/utils/Request.js`.
- Global visual tokens and shared UI styles are located at `src/assets/base.scss`.
- Route definitions are located at `src/router/index.js`.
