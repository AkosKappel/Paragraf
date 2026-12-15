// The Paragraf page: asks the API, then shows the answer next to the provisions it cites.
// Plain DOM, no framework: one form and one result view.

const form = document.querySelector("#ask-form");
const input = document.querySelector("#question");
const button = document.querySelector("#ask-button");
const result = document.querySelector("#result");

let laws = [];
let turnstileWidget = null;

const escape = (text) =>
  text.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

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
              ? `<a class="cite" href="#source-${n}" data-n="${n}" aria-label="Source ${n}">${n}</a>`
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

// Statute text arrives as one string; each odsek starts with "(1)", "(2)", ...
function renderStatute(text) {
  return text
    .split(/\s(?=\(\d+[a-z]?\)\s)/)
    .map((part) => `<p>${escape(part)}</p>`)
    .join("");
}

function renderSource(source) {
  return `
    <article class="provision" id="source-${source.n}" data-n="${source.n}">
      <h3><span class="section">${escape(source.label)}</span> ${escape(source.heading)}</h3>
      <p class="law">${escape(source.law_name)}, ${escape(source.law)} Z. z.</p>
      <div class="statute">${renderStatute(source.text)}</div>
      <div class="provision-actions">
        <button type="button" class="more" hidden>Show the whole ${escape(source.label)}</button>
        <a href="${escape(source.url)}" target="_blank" rel="noopener">Open on Slov-Lex</a>
      </div>
    </article>`;
}

function showStatus(message, detail = "", isError = false) {
  result.hidden = false;
  result.className = "result";
  result.innerHTML = `<p class="status${isError ? " error" : ""}">${escape(message)}${
    detail ? `<small>${detail}</small>` : ""
  }</p>`;
}

function showAnswer(data) {
  if (!data.answer) {
    const names = laws.map((law) => escape(law.name)).join(", ");
    showStatus(
      "The laws Paragraf knows do not answer this question.",
      names ? `It only covers: ${names}.` : "",
    );
    return;
  }
  const cited = new Set(data.citations.map((c) => c.n));
  const sources = [...data.citations].sort((a, b) => a.n - b.n);
  result.hidden = false;
  result.className = "result has-sources";
  result.innerHTML = `
    <div class="answer">
      <h2>Answer</h2>
      <div class="answer-text">${renderAnswer(data.answer, cited)}</div>
    </div>
    <div class="sources">
      <h2>${sources.length === 1 ? "The provision it rests on" : "The provisions it rests on"}</h2>
      ${sources.map(renderSource).join("")}
    </div>`;

  // Collapse only a § that hides a good part of itself; a few hidden lines just annoy.
  for (const statute of result.querySelectorAll(".statute")) {
    if (statute.scrollHeight > statute.clientHeight + 160) {
      const more = statute.parentElement.querySelector(".more");
      more.hidden = false;
      more.addEventListener("click", () => {
        statute.classList.add("open");
        more.hidden = true;
      });
    } else {
      statute.classList.add("open");
    }
  }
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
result.addEventListener("click", (e) => {
  const cite = e.target.closest(".cite");
  if (!cite) return;
  const source = result.querySelector(`#source-${cite.dataset.n}`);
  source.classList.add("lit");
  setTimeout(() => source.classList.remove("lit"), 1600);
});

async function ask(question) {
  const headers = { "Content-Type": "application/json" };
  if (turnstileWidget !== null) {
    const token = window.turnstile.getResponse(turnstileWidget);
    if (!token) {
      showStatus("Wait for the check below the question to finish, then ask again.");
      return;
    }
    headers["X-Turnstile-Token"] = token;
  }
  button.disabled = true;
  button.textContent = "Asking";
  showStatus("Reading the laws.", "An answer takes 5 to 20 seconds.");
  try {
    const response = await fetch("ask", {
      method: "POST",
      headers,
      body: JSON.stringify({ question }),
    });
    const data = await response.json().catch(() => ({}));
    if (response.ok) {
      showAnswer(data);
      result.scrollIntoView({ block: "start" });
    } else if (response.status === 422) {
      showStatus("Write a question of 3 to 1,000 characters.", "", true);
    } else {
      showStatus(data.detail || `The server answered ${response.status}.`, "", true);
    }
  } catch {
    showStatus("Paragraf could not be reached. Check your connection and ask again.", "", true);
  } finally {
    button.disabled = false;
    button.textContent = "Ask";
    if (turnstileWidget !== null) window.turnstile.reset(turnstileWidget); // tokens are single-use
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const question = input.value.trim();
  if (question.length < 3) {
    input.focus();
    return;
  }
  ask(question);
});

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey && !event.isComposing) {
    event.preventDefault();
    form.requestSubmit();
  }
});

for (const example of document.querySelectorAll(".example")) {
  example.addEventListener("click", () => {
    input.value = example.textContent;
    form.requestSubmit();
  });
}

async function start() {
  const [config, lawList] = await Promise.all([
    fetch("config").then((r) => r.json()),
    fetch("laws").then((r) => r.json()),
  ]).catch(() => [{}, []]);
  laws = lawList;
  document.querySelector("#laws").innerHTML = laws
    .map(
      (law) =>
        `<li><a href="${escape(law.url)}">${escape(law.name)}</a>, version of ${new Date(
          law.version,
        ).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" })}</li>`,
    )
    .join("");

  if (config.turnstile_site_key) {
    const script = document.createElement("script");
    script.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
    script.onload = () => {
      turnstileWidget = window.turnstile.render("#turnstile", {
        sitekey: config.turnstile_site_key,
        size: "flexible",
      });
    };
    document.head.append(script);
  }
}

start();
