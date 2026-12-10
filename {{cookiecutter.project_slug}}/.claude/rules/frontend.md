---
paths:
  - "frontend/**"
  - "{{ cookiecutter.project_slug }}/templates/spa.html"
  - "{{ cookiecutter.project_slug }}/spa/**"
---

# Frontend (Vue 3 + Vite)

- Source lives in `frontend/src/`: `main.ts`, `App.vue`, `router/`, `stores/` (Pinia), `views/`, shadcn-vue components in `components/ui/`, helpers in `lib/`, styles in `assets/main.css`.
- The `spa` app (`{{ cookiecutter.project_slug }}/spa/`) serves `{{ cookiecutter.project_slug }}/templates/spa.html` for every URL under `/app/`; Vue Router (`createWebHistory('/app/')`) takes over from there. django-vite loads the dev server when `DEBUG` is on and the built files otherwise.
- The frontend uses pnpm, not npm. Run commands from `frontend/`: `pnpm run dev`, `pnpm run build` (type-checks with `vue-tsc`, then builds into `{{ cookiecutter.project_slug }}/static/dist`), `pnpm run lint`, `pnpm run format`.
- UI components come from shadcn-vue (`frontend/components.json`). Use the `shadcn-vue` skill or the MCP server in `.mcp.json` to find and add them, and run the CLI from `frontend/` with the installed version (`pnpm exec shadcn-vue add <name>`) where the skill shows `npx shadcn-vue@latest`. Don't hand-write a component the registry already provides, and don't edit `src/components/ui/` by hand; ESLint skips it because the CLI generates it.
- For whole page sections (hero, pricing, navbar, login, dashboards), check the `@shadcnblocksvue` registry before writing one: `pnpm exec shadcn-vue add @shadcnblocksvue/<block>` puts it in `src/components/block/` with the ui components it needs. When the CLI asks to overwrite an existing file such as `src/lib/utils.ts`, answer no, then run `pnpm run format`. Like `src/components/ui/`, ESLint skips `src/components/block/` and the blocks aren't edited by hand: use them from views and pass content through their props, and don't keep their default text, `#` links or placeholder images, which load from the shadcnblocksvue CDN. To change a block's markup, copy it into a new component outside `block/` and edit the copy. Pro blocks need `SHADCNBLOCKS_API_KEY` in `frontend/.env.local` and an `Authorization: Bearer ${SHADCNBLOCKS_API_KEY}` header on the registry in `components.json`; without a key, use only the free blocks. The animations, colors and `container` style the blocks use live in `src/assets/shadcnblocks.css`; keep the app theme in `main.css`. Leave `font` out of `components.json`: with it, `add` puts a Google Fonts `@import` in `main.css`, and the font is already self-hosted.
- `.claude/skills/shadcn-vue/` is vendored from the shadcn-vue repository (`skills/shadcn-vue` at commit `0bfec13a`); update it by copying a newer version from there.
- `SpaView` embeds `app_config` in the page, which `src/lib/django.ts` reads and `stores/session.ts` exposes. Keep it to what the app needs at startup (the user, account URLs); keep `AppConfig` in sync when you change it.
- Talk to Django through its API under `/api/`; don't duplicate business rules in the frontend.
- Add packages with `pnpm add <pkg>` (`-D` for tooling) from `frontend/`; never edit `pnpm-lock.yaml` by hand. If install fails with `ERR_PNPM_IGNORED_BUILDS`, a new dependency wants to run a build script: ask before allowing it under `allowBuilds` in `pnpm-workspace.yaml`.
- Run `pnpm run lint`, `pnpm run format` and `pnpm run build` before finishing a frontend change.
