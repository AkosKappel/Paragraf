# 0013: The web page is a prerendered SvelteKit app

*Status: Accepted · Date: 2026-12-20*

## Context

The web page started as one HTML file, one stylesheet and one script with no build step. With an English and a Slovak interface, a redesign and accessibility work, the script built most of the page from HTML strings, and the Slovak text existed only after the script ran, so search engines saw English only.

## Options

- **Keep plain HTML, CSS and JavaScript.** No toolchain, but string-built markup, no types and no unit tests for the parsing.
- **SvelteKit with the static adapter.** Components and TypeScript, each language prerendered as its own page, small runtime. Adds Node and pnpm to the build.
- **Next.js or another React setup.** Familiar, but a larger runtime for one form, and its static export drops most of what it adds.
- **Astro with an interactive island.** Strong for content sites; this page is almost all interactive, so it would be Astro plus a component framework.

## Decision

SvelteKit 3 with `@sveltejs/adapter-static`, in `frontend/`. Every page is prerendered at build time (`/` in English, `/sk/` in Slovak) into the Python package's `web/` folder, which FastAPI serves as static files as before. No Node server runs in production; the Docker image builds the page in a Node stage.

## Consequences

- Each language has its own address, `<html lang>`, title, description, canonical link and `hreflang` alternates, all in the HTML before any script runs.
- The answer's markdown and the statute text are parsed into data and rendered by components, with no `{@html}`; the parsing has Vitest tests.
- Development runs two servers: uvicorn for the API and `pnpm dev`, which passes API paths through to it.
- The Python tests no longer check the page: without a frontend build, `/` is a 404 and the API still works. CI checks and builds the frontend in its own job.
