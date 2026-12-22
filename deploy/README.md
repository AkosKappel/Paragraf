# Production deployment

The live app runs from its own folder, `~/deploy/paragraf`, not from this repository, so the development checkout can change without touching it. Everyday commands, updates and troubleshooting are in the server's own documentation (`infra/apps/paragraf/operations.md`).

## First setup

1. Create the folders and copy the files, from the repository root:

   ```bash
   mkdir -p ~/deploy/paragraf/{cloudflared,nginx} ~/logs/paragraf
   cp deploy/compose.yaml deploy/compose.cloudflare.yaml ~/deploy/paragraf/
   cp deploy/nginx/default.conf ~/deploy/paragraf/nginx/
   cp -n deploy/.env.example ~/deploy/paragraf/.env && chmod 600 ~/deploy/paragraf/.env
   ```

2. Fill in `.env`, with `IMAGE_TAG` from the latest green CI run on `main`.
3. Store the tunnel token (create the tunnel first if there is none: `cloudflared tunnel create paragraf` and `cloudflared tunnel route dns paragraf paragraf.akoskappel.dev`):

   ```bash
   (umask 077; printf 'TUNNEL_TOKEN=%s\n' "$(cloudflared tunnel token paragraf)" > ~/deploy/paragraf/cloudflared/tunnel.env)
   ```

4. Start only the database and load the corpus. Dump it from a development database that has been ingested (see the [README](../README.md)):

   ```bash
   (cd backend && docker compose up -d --wait && docker compose exec -T db pg_dump -U paragraf -d paragraf -Fc) > /tmp/paragraf.dump
   cd ~/deploy/paragraf && docker compose up -d --wait db
   docker compose exec -T db pg_restore -U paragraf -d paragraf --clean --if-exists --no-owner --exit-on-error < /tmp/paragraf.dump
   rm /tmp/paragraf.dump
   ```

5. Start the rest with `docker compose up -d`. The first start downloads the embedding model (about 570 MB). Check `curl -s http://127.0.0.1:8089/health`, then ask a question on the public page.

When a file in this folder changes, copy it to the deploy folder and run `docker compose up -d` there.
