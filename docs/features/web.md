# Web page

The API serves a single page at `/`: ask a question in Slovak or English, read the answer next to the provisions it cites. Plain HTML, CSS and JavaScript in `src/paragraf/web/`, no build step.

## What it does

- The answer's `[n]` markers become links. Pointing at one, or focusing it with the keyboard, swipes a highlighter over the cited §; clicking scrolls to it.
- Each cited provision shows its full text, split into odseky, with a link to the official version on Slov-Lex. A long § is cut to a preview with a "Show the whole §" button.
- When the laws do not cover a question, the page says so and lists the six laws it knows.
- Errors say what happened: a busy model, a rate limit, a failed bot check, no connection.
- The footer says it is not legal advice and lists each law with its pinned version.

Design: cool grey paper, ink blue-black, one citation blue and a highlighter yellow; Literata for answers and statute text, Instrument Sans for the interface (both from Google Fonts). The highlighter is the one bold element; motion is limited to it and respects reduced-motion settings. Checked at 1360 px and 390 px wide.

## Protecting the free quota

Every question spends free-tier LLM requests, so `/ask` and `/search` (the endpoints that call the LLM) are guarded in `guard.py`:

| Guard | Default | Setting |
| --- | --- | --- |
| Questions per client address per hour | 10 | `PARAGRAF_LIMIT_PER_HOUR` |
| Questions per day for everyone | 200 | `PARAGRAF_LIMIT_PER_DAY` |
| Cloudflare Turnstile | Off | `TURNSTILE_SITE_KEY` and `TURNSTILE_SECRET_KEY` |

The free tier allows 500 requests per model per day, and each question takes two (rerank and answer), so the daily cap stays well under 250 and leaves room for evals. Reranking falls back to a second model with its own quota; answering does not.

A refused request gets 429 (limit) or 403 (bot check) with a message the page shows. With Turnstile on, the page loads the widget, sends its single-use token in the `X-Turnstile-Token` header and resets it after each question.

Behind a reverse proxy the client address comes from `X-Forwarded-For`; uvicorn trusts it only from the addresses in `FORWARDED_ALLOW_IPS`, which the deploy sets to the proxy's.

## Limits

- The counts live in memory: they reset on restart and do not add up across several containers. One container is the plan; a shared store is the upgrade.
- The answer arrives in one piece after 5 to 20 seconds, not streamed.
- Fonts come from Google Fonts, which sees each visitor's address. Self-hosting the two fonts removes that.
- The MCP tools at `/mcp/` are not rate-limited: they make no LLM calls.
