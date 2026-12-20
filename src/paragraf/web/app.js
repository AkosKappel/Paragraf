// The Paragraf page: asks the API, then shows the answer next to the provisions it cites.
// Plain DOM, no framework: one form and one result view, in English or Slovak.

const STRINGS = {
  en: {
    locale: "en-GB",
    title: "Paragraf: answers from Slovak law, with the § they rest on",
    description:
      "Ask a question about Slovak law in Slovak or English. Every answer cites the exact provision, and says so when the laws do not cover the question.",
    language: "Language",
    heading: "Ask about Slovak law.",
    lede: "Answers come only from six Slovak laws, and every claim points to the § it rests on. When the laws do not cover a question, Paragraf says so instead of guessing.",
    label: "Your question, in Slovak or English",
    placeholder: "Ako dlho môže trvať skúšobná doba?",
    hint: "Enter asks, Shift+Enter starts a new line.",
    ask: "Ask",
    asking: "Asking",
    examples: "Or try:",
    exampleQuestions: [
      ["en", "How long can a probation period be?"],
      ["sk", "Koľko dní dovolenky mi patrí?"],
      ["en", "Can I return something I bought online?"],
    ],
    tooShort: "Write a question of at least 3 characters.",
    waitForCheck: "Wait for the check below the question to finish, then ask again.",
    loading: "Reading the laws.",
    loadingDetail: "An answer takes 5 to 20 seconds.",
    notFound: "The laws Paragraf knows do not answer this question.",
    covers: "It only covers these laws:",
    sourceCount: (count) => (count === 1 ? "1 source" : `${count} sources`),
    answer: "Answer",
    sources: (count) => (count === 1 ? "The provision it rests on" : "The provisions it rests on"),
    source: (n) => `Source ${n}`,
    showWhole: (label) => `Show the whole ${label}`,
    showLess: "Show less",
    openSlovLex: "Open on Slov-Lex",
    newTab: "(opens in a new tab)",
    copyLink: "Copy link",
    copied: "Link copied.",
    errors: {
      0: "Paragraf could not be reached. Check your connection and ask again.",
      422: "Write a question of 3 to 1,000 characters.",
    },
    serverError: (status) => `The server answered ${status}.`,
    version: (date) => `version of ${date}`,
    laws: "Laws covered",
    featuresTitle: "How Paragraf answers",
    citesTitle: "Every claim cites its §",
    citesText: "Each answer points to the provisions it comes from, shown in full beside it.",
    refusesTitle: "Says when it does not know",
    refusesText:
      'When the six laws do not cover a question, you get a plain "not covered" instead of a guess.',
    languagesTitle: "Slovak or English",
    languagesText:
      "Ask in either language and the answer follows it. The cited text stays in the official Slovak.",
    disclaimer:
      'Not legal advice. The text comes from <a href="https://www.slov-lex.sk/">Slov-Lex</a>, the official collection of Slovak laws, in the versions listed here. Answers are written by a language model from that text, so check the cited provision before you rely on one.',
    project:
      '<a href="https://github.com/AkosKappel/Paragraf">Source code on GitHub</a> · <a href="docs">API documentation</a>',
  },
  sk: {
    locale: "sk-SK",
    title: "Paragraf: odpovede zo slovenských zákonov s paragrafom, o ktorý sa opierajú",
    description:
      "Opýtajte sa na slovenské právo po slovensky alebo po anglicky. Každá odpoveď cituje presné ustanovenie, a keď zákony otázku nepokrývajú, Paragraf to povie.",
    language: "Jazyk",
    heading: "Opýtajte sa na slovenské právo.",
    lede: "Odpovede pochádzajú iba zo šiestich slovenských zákonov a každé tvrdenie odkazuje na paragraf, o ktorý sa opiera. Keď zákony otázku nepokrývajú, Paragraf to povie namiesto hádania.",
    label: "Vaša otázka, po slovensky alebo po anglicky",
    placeholder: "Aká je výpovedná doba, keď dám výpoveď?",
    hint: "Enter otázku odošle, Shift+Enter začne nový riadok.",
    ask: "Opýtať sa",
    asking: "Pýtam sa",
    examples: "Alebo skúste:",
    exampleQuestions: [
      ["sk", "Ako dlho môže trvať skúšobná doba?"],
      ["sk", "Koľko dní dovolenky mi patrí?"],
      ["sk", "Môžem vrátiť tovar kúpený cez internet?"],
    ],
    tooShort: "Napíšte otázku s aspoň 3 znakmi.",
    waitForCheck: "Počkajte, kým sa dokončí overenie pod otázkou, a opýtajte sa znova.",
    loading: "Čítam zákony.",
    loadingDetail: "Odpoveď trvá 5 až 20 sekúnd.",
    notFound: "Zákony, ktoré Paragraf pozná, na túto otázku neodpovedajú.",
    covers: "Pozná iba tieto zákony:",
    sourceCount: (count) => `${count} ${count === 1 ? "zdroj" : count < 5 ? "zdroje" : "zdrojov"}`,
    answer: "Odpoveď",
    sources: (count) =>
      count === 1 ? "Ustanovenie, o ktoré sa opiera" : "Ustanovenia, o ktoré sa opiera",
    source: (n) => `Zdroj ${n}`,
    showWhole: (label) => `Zobraziť celý ${label}`,
    showLess: "Zobraziť menej",
    openSlovLex: "Otvoriť na Slov-Lexe",
    newTab: "(otvorí sa na novej karte)",
    copyLink: "Kopírovať odkaz",
    copied: "Odkaz je skopírovaný.",
    // The API's messages are English, so Slovak uses its own per status code.
    errors: {
      0: "Paragraf je nedostupný. Skontrolujte pripojenie a opýtajte sa znova.",
      403: "Overenie, že nie ste robot, zlyhalo. Obnovte stránku a skúste to znova.",
      422: "Napíšte otázku s dĺžkou 3 až 1 000 znakov.",
      429: "Príliš veľa otázok. Skúste to znova neskôr.",
      503: "Jazykový model alebo databáza sú práve nedostupné. Skúste to znova neskôr.",
    },
    serverError: (status) => `Server odpovedal kódom ${status}.`,
    version: (date) => `znenie k ${date}`,
    laws: "Zákony, ktoré Paragraf pozná",
    featuresTitle: "Ako Paragraf odpovedá",
    citesTitle: "Každé tvrdenie cituje paragraf",
    citesText: "Každá odpoveď odkazuje na ustanovenia, z ktorých vychádza, a tie sú celé zobrazené vedľa nej.",
    refusesTitle: "Povie, keď nevie",
    refusesText:
      "Keď šesť zákonov otázku nepokrýva, Paragraf to jasne povie namiesto hádania.",
    languagesTitle: "Po slovensky aj po anglicky",
    languagesText:
      "Pýtajte sa v ktoromkoľvek z jazykov, odpoveď príde v rovnakom. Citovaný text ostáva v oficiálnej slovenčine.",
    disclaimer:
      'Nejde o právne poradenstvo. Text pochádza zo <a href="https://www.slov-lex.sk/">Slov-Lexu</a>, oficiálnej zbierky slovenských zákonov, v uvedených zneniach. Odpovede píše jazykový model z tohto textu, preto si citované ustanovenie pred použitím overte.',
    project:
      '<a href="https://github.com/AkosKappel/Paragraf">Zdrojový kód na GitHube</a> · <a href="docs">Dokumentácia API</a>',
  },
};

const form = document.querySelector("#ask-form");
const input = document.querySelector("#question");
const button = document.querySelector("#ask-button");
const inputError = document.querySelector("#question-error");
const result = document.querySelector("#result");
const announcer = document.querySelector("#announce");

let lang = pickLanguage();
let laws = [];
let view = null; // what #result shows, kept so a language switch can draw it again
let busy = false;
let turnstileWidget = null;
let pendingQuestion = null; // from a shared link, asked once the bot check has a token

const t = () => STRINGS[lang];

const escape = (text) => String(text).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

function stored(key, value) {
  try {
    if (value === undefined) return localStorage.getItem(key);
    localStorage.setItem(key, value);
  } catch {
    return null; // storage can be off; the choice then lasts for this page only
  }
}

function pickLanguage() {
  const asked = new URLSearchParams(location.search).get("lang");
  if (asked && Object.hasOwn(STRINGS, asked)) return asked;
  const saved = stored("lang");
  if (saved && Object.hasOwn(STRINGS, saved)) return saved;
  // Czech readers get Slovak: closer to them than English.
  return navigator.languages.some((l) => /^(sk|cs)\b/i.test(l)) ? "sk" : "en";
}

function setAddress(params) {
  const url = new URL(location.href);
  for (const [key, value] of Object.entries(params)) url.searchParams.set(key, value);
  history.replaceState(null, "", url);
}

function announce(message) {
  // Cleared first, so the same message twice is still read out.
  announcer.textContent = "";
  setTimeout(() => (announcer.textContent = message), 50);
}

// The model writes light markdown: paragraphs, "* " lists and **bold**.
function renderAnswer(text, cited) {
  const inline = (line) =>
    escape(line)
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\[(\d+(?:\s*,\s*\d+)*)\]/g, (marker, numbers) =>
        numbers
          .split(",")
          .map((n) => n.trim())
          .map((n) =>
            cited.has(Number(n))
              ? `<a class="cite" href="#source-${n}" data-n="${n}" aria-label="${t().source(n)}">${n}</a>`
              : "",
          )
          .join(""),
      );
  return text
    .trim()
    .split(/\n\s*\n/)
    .map((block) => {
      const lines = block.split("\n").map((l) => l.trim()).filter(Boolean);
      if (lines.every((l) => /^[*-]\s+/.test(l))) {
        const items = lines.map((l) => `<li>${inline(l.replace(/^[*-]\s+/, ""))}</li>`);
        return `<ul>${items.join("")}</ul>`;
      }
      return `<p>${lines.map(inline).join("<br>")}</p>`;
    })
    .join("");
}

// Line icons, drawn on a 24 px grid with the stroke from CSS.
const ICONS = {
  alert: '<path d="M12 3.5 2.5 20h19L12 3.5Z" /><path d="M12 10v4.5M12 17.3h.01" />',
  chevron: '<path d="m6 9 6 6 6-6" />',
  external: '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" />',
  help: '<circle cx="12" cy="12" r="9" /><path d="M9.5 9.2a2.6 2.6 0 0 1 5 .9c0 1.7-2.5 2.2-2.5 3.9M12 17.2h.01" />',
  info: '<circle cx="12" cy="12" r="9" /><path d="M12 11v5M12 7.8h.01" />',
  link: '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" />',
};
const icon = (name) => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">${ICONS[name]}</svg>`;

// Statute text arrives as one string; each odsek starts with "(1)", "(2)", ...
function renderStatute(text) {
  return text
    .split(/\s(?=\(\d+[a-z]?\)\s)/)
    .map((part) => {
      const [, number, rest] = part.match(/^(\(\d+[a-z]?\))\s([\s\S]*)$/) ?? [];
      return number
        ? `<p><span class="odsek">${escape(number)}</span>${escape(rest)}</p>`
        : `<p>${escape(part)}</p>`;
    })
    .join("");
}

// The statute is Slovak whatever the page language, so screen readers get lang="sk".
function renderSource(source) {
  const label = escape(source.label);
  return `
    <article class="provision card" id="source-${source.n}" data-n="${source.n}" aria-labelledby="source-${source.n}-title">
      <header class="provision-head">
        <span class="provision-n" aria-hidden="true">${source.n}</span>
        <div>
          <h3 id="source-${source.n}-title"><span class="visually-hidden">${t().source(source.n)}: </span><span lang="sk"><span class="section">${label}</span> ${escape(source.heading)}</span></h3>
          <p class="law" lang="sk">${escape(source.law_name)} · ${escape(source.law)} Z. z.</p>
        </div>
      </header>
      <div class="statute" id="statute-${source.n}" lang="sk">${renderStatute(source.text)}</div>
      <div class="provision-actions">
        <button type="button" class="more" aria-expanded="false" aria-controls="statute-${source.n}" data-label="${label}" hidden><span>${t().showWhole(label)}</span>${icon("chevron")}</button>
        <a href="${escape(source.url)}" target="_blank" rel="noopener">${t().openSlovLex}${icon("external")}<span class="visually-hidden"> ${t().newTab}</span></a>
      </div>
    </article>`;
}

function noticeHTML(iconName, message, detail = "", kind = "", extra = "") {
  return `
    <div class="notice card ${kind}">
      ${icon(iconName)}
      <div>${escape(message)}${detail ? `<small>${escape(detail)}</small>` : ""}${extra}</div>
    </div>`;
}

function loadingHTML() {
  const lines = (widths) =>
    widths.map((w) => `<span class="skeleton" style="width: ${w}%"></span>`).join("");
  const provision = `<div class="provision card">${lines([40, 25])}<br>${lines([100, 96, 98, 70])}</div>`;
  return `
    <div class="answer card" aria-hidden="true">
      <span class="skeleton title"></span>
      ${lines([100, 94, 97, 60])}
    </div>
    <div>
      <p class="loading-note"><strong>${t().loading}</strong> ${t().loadingDetail}</p>
      <div aria-hidden="true">${provision}${provision}</div>
    </div>`;
}

function errorMessage({ status, detail }) {
  if (lang === "en" && detail) return detail;
  return t().errors[status] ?? t().serverError(status);
}

// Draws `view` into #result. `fresh` is false when only the language changed: no focus
// move, announcement or entrance motion then.
function render(fresh = true) {
  result.hidden = !view;
  result.className = "result";
  if (!view) return;
  let message = "";
  if (view.kind === "loading") {
    message = t().loading;
    result.className = "result has-sources";
    result.innerHTML = loadingHTML();
  } else if (view.kind === "error") {
    message = errorMessage(view);
    result.innerHTML = noticeHTML("alert", message, "", "error");
  } else if (view.kind === "message") {
    message = t()[view.key];
    result.innerHTML = noticeHTML("info", message);
  } else if (!view.data.answer) {
    message = t().notFound;
    const chips = laws.length
      ? `<small>${t().covers}</small><ul class="chips" lang="sk">${laws.map((law) => `<li>${escape(law.name)}</li>`).join("")}</ul>`
      : "";
    result.innerHTML = noticeHTML("help", message, "", "", chips);
  } else {
    renderAnswerView(view.data);
    if (fresh) result.querySelector(".answer h2").focus({ preventScroll: true });
  }
  if (fresh && view.kind !== "loading") result.classList.add("enter");
  if (fresh && message) announce(message);
}

function renderAnswerView(data) {
  const cited = new Set(data.citations.map((c) => c.n));
  const sources = [...data.citations].sort((a, b) => a.n - b.n);
  const answerLang = data.language ? ` lang="${escape(data.language)}"` : "";
  const copy = navigator.clipboard
    ? `<div class="card-foot"><button type="button" class="copy-link">${icon("link")}<span>${t().copyLink}</span></button></div>`
    : "";
  result.className = "result has-sources";
  result.innerHTML = `
    <section class="answer card" aria-labelledby="answer-title">
      <div class="card-head">
        <h2 id="answer-title" class="eyebrow" tabindex="-1">${t().answer}</h2>
        <span class="badge">${t().sourceCount(sources.length)}</span>
      </div>
      <div class="answer-text"${answerLang}>${renderAnswer(data.answer, cited)}</div>
      ${copy}
    </section>
    <section class="sources" aria-labelledby="sources-title">
      <div class="sources-head"><h2 id="sources-title" class="eyebrow">${t().sources(sources.length)}</h2></div>
      ${sources.map(renderSource).join("")}
    </section>`;

  // Collapse only a § that hides a good part of itself; a few hidden lines just annoy.
  for (const statute of result.querySelectorAll(".statute")) {
    if (statute.scrollHeight > statute.clientHeight + 160) {
      statute.parentElement.querySelector(".more").hidden = false;
    } else {
      statute.classList.add("open");
    }
  }
}

function show(next) {
  view = next;
  render();
}

// A citation lights up its provision while it is pointed at or focused.
function light(event, on) {
  const cite = event.target.closest?.(".cite");
  if (!cite) return;
  result.querySelector(`#source-${cite.dataset.n}`)?.classList.toggle("lit", on);
}
result.addEventListener("mouseover", (e) => light(e, true));
result.addEventListener("mouseout", (e) => light(e, false));
result.addEventListener("focusin", (e) => light(e, true));
result.addEventListener("focusout", (e) => light(e, false));

result.addEventListener("click", async (event) => {
  const cite = event.target.closest(".cite");
  if (cite) {
    const source = result.querySelector(`#source-${cite.dataset.n}`);
    source.classList.add("lit");
    setTimeout(() => source.classList.remove("lit"), 1600);
    return;
  }

  const more = event.target.closest(".more");
  if (more) {
    const statute = document.getElementById(more.getAttribute("aria-controls"));
    const open = statute.classList.toggle("open");
    more.setAttribute("aria-expanded", String(open));
    more.firstElementChild.textContent = open ? t().showLess : t().showWhole(more.dataset.label);
    if (!open) statute.closest(".provision").scrollIntoView({ block: "nearest" });
    return;
  }

  const copy = event.target.closest(".copy-link");
  if (copy) {
    try {
      await navigator.clipboard.writeText(location.href);
      announce(t().copied);
      copy.lastElementChild.textContent = t().copied;
      setTimeout(() => (copy.lastElementChild.textContent = t().copyLink), 2000);
    } catch {
      // Clipboard refused (permissions); the address bar still has the link.
    }
  }
});

function setBusy(on) {
  busy = on;
  // aria-disabled, not disabled: a disabled button drops the keyboard focus.
  for (const control of [button, ...document.querySelectorAll(".example")]) {
    control.setAttribute("aria-disabled", String(on));
  }
  button.querySelector(".button-label").textContent = on ? t().asking : t().ask;
  result.setAttribute("aria-busy", String(on));
}

async function ask(question) {
  const headers = { "Content-Type": "application/json" };
  if (turnstileWidget !== null) {
    const token = window.turnstile.getResponse(turnstileWidget);
    if (!token) {
      show({ kind: "message", key: "waitForCheck" });
      return;
    }
    headers["X-Turnstile-Token"] = token;
  }
  setBusy(true);
  setAddress({ q: question });
  show({ kind: "loading" });
  try {
    const response = await fetch("ask", {
      method: "POST",
      headers,
      body: JSON.stringify({ question }),
    });
    const data = await response.json().catch(() => ({}));
    if (response.ok) {
      show({ kind: "answer", data });
      result.scrollIntoView({ block: "start" });
    } else {
      show({ kind: "error", status: response.status, detail: data.detail });
    }
  } catch {
    show({ kind: "error", status: 0 });
  } finally {
    setBusy(false);
    if (turnstileWidget !== null) window.turnstile.reset(turnstileWidget); // tokens are single-use
  }
}

function setInvalid(invalid) {
  input.setAttribute("aria-invalid", String(invalid));
  inputError.hidden = !invalid;
  inputError.textContent = invalid ? t().tooShort : "";
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (busy) return;
  const question = input.value.trim();
  if (question.length < 3) {
    setInvalid(true);
    input.focus();
    return;
  }
  setInvalid(false);
  ask(question);
});

input.addEventListener("input", () => {
  if (input.getAttribute("aria-invalid") === "true" && input.value.trim().length >= 3) {
    setInvalid(false);
  }
});

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
    event.preventDefault();
    form.requestSubmit();
  }
});

document.querySelector("#examples").addEventListener("click", (event) => {
  const example = event.target.closest(".example");
  if (!example || busy) return;
  input.value = example.textContent;
  form.requestSubmit();
});

function renderLaws() {
  const date = new Intl.DateTimeFormat(t().locale, { dateStyle: "long" });
  document.querySelector("#laws").innerHTML = laws
    .map(
      (law) =>
        `<li><a href="${escape(law.url)}" lang="sk">${escape(law.name)}</a><small>${escape(law.number)} Z. z., ${t().version(
          date.format(new Date(law.version)),
        )}</small></li>`,
    )
    .join("");
}

function applyLanguage() {
  const s = t();
  document.documentElement.lang = lang;
  document.title = s.title;
  document.querySelector('meta[name="description"]').content = s.description;
  for (const el of document.querySelectorAll("[data-i18n]")) el.innerHTML = s[el.dataset.i18n];
  for (const el of document.querySelectorAll("[data-i18n-label]")) {
    el.setAttribute("aria-label", s[el.dataset.i18nLabel]);
  }
  for (const link of document.querySelectorAll(".languages a")) {
    link.setAttribute("aria-current", String(link.dataset.lang === lang));
  }
  input.placeholder = s.placeholder;
  document.querySelector("#examples").innerHTML = s.exampleQuestions
    .map(([l, q]) => `<button type="button" class="example" lang="${l}">${escape(q)}</button>`)
    .join(" ");
  if (input.getAttribute("aria-invalid") === "true") setInvalid(true);
  setBusy(busy);
  renderLaws();
  render(false);
}

for (const link of document.querySelectorAll(".languages a")) {
  link.addEventListener("click", (event) => {
    event.preventDefault();
    lang = link.dataset.lang;
    stored("lang", lang);
    setAddress({ lang });
    applyLanguage();
  });
}

function loadTurnstile(siteKey) {
  const script = document.createElement("script");
  script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
  script.onload = () => {
    turnstileWidget = window.turnstile.render("#turnstile", {
      sitekey: siteKey,
      size: "flexible",
      language: lang,
      callback: () => {
        if (pendingQuestion) form.requestSubmit();
        pendingQuestion = null;
      },
    });
  };
  document.head.append(script);
}

async function start() {
  applyLanguage();
  // A shared link (?q=...) asks its question straight away.
  pendingQuestion = new URLSearchParams(location.search).get("q");
  if (pendingQuestion) input.value = pendingQuestion;

  const [config, lawList] = await Promise.all([
    fetch("config").then((r) => r.json()),
    fetch("laws").then((r) => r.json()),
  ]).catch(() => [{}, []]);
  laws = lawList;
  renderLaws();

  if (config.turnstile_site_key) {
    loadTurnstile(config.turnstile_site_key);
  } else if (pendingQuestion) {
    pendingQuestion = null;
    form.requestSubmit();
  }
}

start();
