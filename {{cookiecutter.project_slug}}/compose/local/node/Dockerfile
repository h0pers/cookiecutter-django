FROM docker.io/node:26.5-bookworm-slim

{% if cookiecutter.frontend_pipeline == 'Vite + Vue' -%}
# Keep the tag in sync with packageManager in frontend/package.json
COPY --from=ghcr.io/pnpm/pnpm:12.28.0 /opt/pnpm /opt/pnpm
RUN for bin in pnpm pn pnpx pnx; do ln -s "/opt/pnpm/$bin" "/usr/local/bin/$bin"; done
# Same store path at build and run time, so `pnpm add` works in the container
ENV pnpm_config_store_dir=/var/cache/pnpm

WORKDIR /app/frontend

COPY ./frontend/package.json ./frontend/pnpm-lock.yaml ./frontend/pnpm-workspace.yaml ./

RUN --mount=type=cache,id=pnpm,target=/var/cache/pnpm pnpm install --frozen-lockfile
{%- else -%}
WORKDIR /app

COPY ./package.json /app

RUN npm install && npm cache clean --force
{%- endif %}

ENV PATH=./node_modules/.bin/:$PATH
