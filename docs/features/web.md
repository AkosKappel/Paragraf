# Web page

The API serves the web page: ask a question in Slovak or English, read the answer next to the provisions it cites. It is a SvelteKit app in `frontend/`, prerendered into `backend/src/paragraf/web/` and served by FastAPI as static files ([0013](../decisions/0013-sveltekit-prerendered-web-page.md)).

## What it does

- The answer's `[n]` markers become links. Pointing at one, or focusing it with the keyboard, swipes a highlighter over the cited §; clicking scrolls to it.
- Each cited provision shows its full text, split into odseky, with a link to the official version on Slov-Lex. A long § is cut to a preview with a "Show the whole §" button.
- When the laws do not cover a question, the page says so and lists the six laws it knows.
- Errors say what happened: a busy model, a rate limit, a failed bot check, a bot check that a blocker kept from loading, no connection. An unknown address gets a short page in both languages (`frontend/static/404.html`).
- The footer says it is not legal advice and lists each law with its pinned version.
- English at `/`, Slovak at `/sk/`, each prerendered with its own `<html lang>`, title and description. A visitor to `/` who chose Slovak before (local storage), or whose browser prefers Slovak or Czech, goes to `/sk/`; an explicit `/sk/` address is never redirected. The switch in the header changes the language without losing a shown answer. Statute text, law names and the answer carry their own `lang` (the API returns the answer's language), so screen readers pronounce them right.
- The address carries the question (`?q=`): a shared link asks it on load, once the bot check (if on) has a token. "Copy link" puts it on the clipboard. The server logs leave the question out: nginx logs `?q=-` and the app no query string at all, and the referrer policy keeps the address out of the page's own requests.
- A note under the question box says that questions go to Google Gemini and asks to leave out personal details.

Design: an editorial reference page in a Swiss, minimal style. Cool grey paper with a faint blue wash at the top, ink blue-black, one citation blue and a highlighter yellow, with a dark palette for dark system settings. Literata for answers and statute text, Instrument Sans for the interface, both self-hosted (`frontend/static/fonts/`, Latin and Latin Extended subsets as variable woff2), and thin line icons drawn inline as SVG.

- The hero carries a large, faint § as a watermark. The question box is one raised card with the Ask button inside it, which shows a spinner while a question runs. Three cards below state what Paragraf promises.
- While waiting, a skeleton in the shape of the answer and two provisions holds the layout, so nothing jumps when the answer arrives.
- The answer is a card with a source count. Each provision is a card whose number badge matches the `[n]` chip in the answer. Odsek numbers hang in the margin, and the highlighter is the one bold element.
- "Not covered" and errors are notice cards with an icon; "not covered" lists the six laws as chips.
- A new result rises in briefly. Hover and focus states fade over 0.15 to 0.25 s. All motion stops under reduced-motion settings.

Checked at 1360 px and 390 px wide, light and dark.

## How it is built

| Path | Contents |
| --- | --- |
| `frontend/src/routes/[[lang=lang]]/+page.svelte` | The page: form, state, calls to the API, head tags per language |
| `frontend/src/lib/components/` | Masthead, answer, provision, notices, loading skeleton, features, footer |
| `frontend/src/lib/i18n.ts` | English and Slovak text, one object each, checked against each other by TypeScript |
| `frontend/src/lib/text.ts` | The answer's light markdown and the statute's odseky parsed into data, so nothing goes through `{@html}` (tested) |
| `frontend/src/lib/api.ts` | Types for the API's responses and the `/ask` call |
| `frontend/src/app.css` | One global stylesheet: tokens, light and dark palettes, every component's styles |
| `frontend/static/` | Fonts, favicon, Open Graph image, `robots.txt`, `sitemap.xml` |

`pnpm dev` in `frontend/` serves the page on port 5173 and passes `/ask`, `/laws`, `/config` and the other API paths through to uvicorn on port 8000. `pnpm build` writes the prerendered site to `backend/src/paragraf/web/` (ignored by git); the Docker image does the same in a Node stage.

## Accessibility and search

- Status messages (loading, not found, errors) are read out through one `role="status"` element; a finished answer moves the focus to its heading instead of reading the whole result.
- While a question runs, the buttons are `aria-disabled` rather than disabled, so the keyboard focus stays put. A too-short or too-long question gets an inline message tied to the field.
- "Show the whole §" is a toggle with `aria-expanded`. Links to Slov-Lex say they open a new tab. In forced-colors mode the lit provision gets an outline, since backgrounds are dropped there.
- Search engines get a description, canonical address, `hreflang` alternates for both languages, Open Graph and Twitter cards (`og.png`, 1200 by 630), JSON-LD for a `WebApplication`, `robots.txt` and `sitemap.xml`. These name `https://paragraf.akoskappel.dev/`; change them together if the address changes. `robots.txt` keeps crawlers (and Google's page renderer) off `/ask`, `/search` and `/mcp/`, so indexing spends no LLM quota.

## Protecting the free quota

Every question spends free-tier LLM requests, so `/ask` and `/search` (the endpoints that call the LLM) are guarded in `guard.py`:

| Guard | Default | Setting |
| --- | --- | --- |
| Questions per client address per hour | 10 | `PARAGRAF_LIMIT_PER_HOUR` |
| Questions per client address per day | 40 | A fifth of the limit for everyone |
| Questions per day for everyone | 200 | `PARAGRAF_LIMIT_PER_DAY` |
| Cloudflare Turnstile | Off | `TURNSTILE_SITE_KEY` and `TURNSTILE_SECRET_KEY` |

The free tier allows 500 requests per model per day, and each question takes two (rewrite and answer): 200 questions use 400, which leaves some room for evals. The day starts at midnight Pacific time, when Gemini resets its quota. An IPv6 visitor counts by /64 network, since one usually controls all of it. Rewriting falls back to a second model with its own quota; answering does not.

A refused request gets 429 (limit) or 403 (bot check) with a message the page shows. With Turnstile on, the page loads the widget, sends its single-use token in the `X-Turnstile-Token` header and resets it after each question. Until the token is there, asking shows a notice instead of sending a request that would be refused.

Behind a reverse proxy the client address comes from `X-Forwarded-For`; uvicorn trusts it only from the addresses in `FORWARDED_ALLOW_IPS`, which the deploy sets to the proxy's.

## Security headers

The build writes a Content-Security-Policy into each page (`csp` in `frontend/vite.config.ts`): scripts only from the page itself, by hash when inline, and from Turnstile. The deploy's nginx adds what a page cannot say about itself: no framing, `nosniff`, HSTS and a referrer policy. It also lets browsers keep the hashed files under `/_app/immutable/` for a year.

## Limits

- nginx's error log prints the full address of a request that fails at the proxy (the app is down, for example), a shared question included; nginx cannot change that format.
- The counts live in memory: they reset on restart and do not add up across several containers. One container is the plan; a shared store is the upgrade.
- The answer arrives in one piece after 5 to 20 seconds, not streamed.
- The API's error messages are English. The Slovak page shows its own message per status code (as the English one does for an answer without a message, such as nginx's), which drops details such as the minutes until the rate limit resets.
- The MCP tools at `/mcp/` do not count against these limits: they make no LLM calls. nginx limits them instead ([MCP](mcp.md#limits)).
