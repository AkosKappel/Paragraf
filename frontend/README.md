# Paragraf frontend

The web page: SvelteKit 3 with TypeScript, prerendered by the static adapter into `../backend/src/paragraf/web/`, which the API serves. English is at `/`, Slovak at `/sk/`. Run the commands below from this folder with Node 24 and pnpm.

```bash
pnpm install
pnpm dev      # http://localhost:5173; API paths go to uvicorn on port 8000
pnpm build    # prerenders the site for the API to serve
pnpm lint && pnpm check && pnpm test
```

How the page works, its accessibility and search details and its limits are in [docs/features/web.md](../docs/features/web.md).
