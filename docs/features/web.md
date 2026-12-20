# Web page

The API serves a single page at `/`: ask a question in Slovak or English, read the answer next to the provisions it cites. Plain HTML, CSS and JavaScript in `src/paragraf/web/`, no build step.

## What it does

- The answer's `[n]` markers become links. Pointing at one, or focusing it with the keyboard, swipes a highlighter over the cited §; clicking scrolls to it.
- Each cited provision shows its full text, split into odseky, with a link to the official version on Slov-Lex. A long § is cut to a preview with a "Show the whole §" button.
- When the laws do not cover a question, the page says so and lists the six laws it knows.
- Errors say what happened: a busy model, a rate limit, a failed bot check, no connection.
- The footer says it is not legal advice and lists each law with its pinned version.
- English or Slovak interface: `?lang=`, then the visitor's earlier choice (local storage), then the browser's languages (Slovak for `sk` and `cs`). The switch in the header changes the text in place, including a shown answer. Statute text, law names and the answer carry their own `lang` (the API returns the answer's language), so screen readers pronounce them right.
- The address carries the question (`?q=`): a shared link asks it on load, once the bot check (if on) has a token. "Copy a link to this question" puts it on the clipboard.

Design: an editorial reference page in a Swiss, minimal style. Cool grey paper with a faint blue wash at the top, ink blue-black, one citation blue and a highlighter yellow, with a dark palette for dark system settings. Literata for answers and statute text, Instrument Sans for the interface, both self-hosted (`web/fonts/`, Latin and Latin Extended subsets as variable woff2), and thin line icons drawn inline as SVG.

- The hero carries a large, faint § as a watermark. The question box is one raised card with the Ask button inside it, which shows a spinner while a question runs. Three cards below state what Paragraf promises.
- While waiting, a skeleton in the shape of the answer and two provisions holds the layout, so nothing jumps when the answer arrives.
- The answer is a card with a source count. Each provision is a card whose number badge matches the `[n]` chip in the answer. Odsek numbers hang in the margin, and the highlighter is the one bold element.
- "Not covered" and errors are notice cards with an icon; "not covered" lists the six laws as chips.
- A new result rises in briefly. Hover and focus states fade over 0.15 to 0.25 s. All motion stops under reduced-motion settings.

Checked at 1360 px and 390 px wide, light and dark.

## Accessibility and search

- Status messages (loading, not found, errors) are read out through one `role="status"` element; a finished answer moves the focus to its heading instead of reading the whole result.
- While a question runs, the buttons are `aria-disabled` rather than disabled, so the keyboard focus stays put. A too-short question gets an inline message tied to the field.
- "Show the whole §" is a toggle with `aria-expanded`. Links to Slov-Lex say they open a new tab. In forced-colors mode the lit provision gets an outline, since backgrounds are dropped there.
- Search engines get a description, canonical address, Open Graph and Twitter cards (`og.png`, 1200 by 630), JSON-LD for a `WebApplication`, `robots.txt` and `sitemap.xml`. These name `https://paragraf.akoskappel.dev/`; change them together if the address changes. `robots.txt` keeps crawlers (and Google's page renderer) off `/ask`, `/search` and `/mcp/`, so indexing spends no LLM quota.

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
- The interface is translated in the browser, so search engines index the English text; the Slovak version has no address of its own beyond `?lang=sk`.
- The API's error messages are English. The Slovak page shows its own message per status code, which drops details such as the minutes until the rate limit resets.
- The MCP tools at `/mcp/` are not rate-limited: they make no LLM calls.
