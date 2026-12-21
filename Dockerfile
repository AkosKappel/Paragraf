# The API image, with the web page built into the Python package. The embedding model is not
# baked in: it downloads on first start into /models (about 570 MB), which the deploy mounts
# as a volume.
FROM node:24-trixie-slim AS frontend
RUN corepack enable
WORKDIR /app/frontend
COPY frontend/package.json frontend/pnpm-lock.yaml frontend/pnpm-workspace.yaml ./
RUN --mount=type=cache,target=/root/.cache/pnpm pnpm install --frozen-lockfile
COPY frontend ./
# Writes the prerendered pages to /app/backend/src/paragraf/web.
RUN pnpm build

FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim AS build
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_NO_DEV=1 UV_PYTHON_DOWNLOADS=0
WORKDIR /app
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=backend/uv.lock,target=uv.lock \
    --mount=type=bind,source=backend/pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project
COPY backend/pyproject.toml backend/uv.lock backend/README.md ./
COPY backend/src ./src
COPY --from=frontend /app/backend/src/paragraf/web ./src/paragraf/web
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-editable

FROM python:3.14-slim-trixie
# The app runs from the copied venv, so pip (which vendors an outdated setuptools) goes.
RUN python -m pip uninstall --yes --root-user-action=ignore pip \
    && groupadd --system --gid 999 paragraf \
    && useradd --system --gid 999 --uid 999 --no-create-home paragraf \
    && mkdir /models && chown paragraf:paragraf /models
WORKDIR /app
COPY --from=build /app/.venv /app/.venv
COPY backend/corpus.toml ./
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1 PARAGRAF_MODEL_DIR=/models
USER paragraf
EXPOSE 8000
HEALTHCHECK --start-period=5m CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"]
CMD ["uvicorn", "paragraf.api:app", "--host", "0.0.0.0", "--port", "8000"]
