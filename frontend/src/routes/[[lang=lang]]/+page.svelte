<script lang="ts">
	import { goto } from '$app/navigation';
	import { resolve } from '$app/paths';
	import { ask, getJSON, type AskResponse, type Config, type Law } from '#lib/api.js';
	import AnswerView from '#lib/components/AnswerView.svelte';
	import Features from '#lib/components/Features.svelte';
	import Icon from '#lib/components/Icon.svelte';
	import Loading from '#lib/components/Loading.svelte';
	import Masthead from '#lib/components/Masthead.svelte';
	import Notice from '#lib/components/Notice.svelte';
	import SiteFooter from '#lib/components/SiteFooter.svelte';
	import { errorMessage, preferredLanguage, strings } from '#lib/i18n.js';
	import { onMount, tick } from 'svelte';

	const SITE = 'https://paragraf.akoskappel.dev/';

	type View =
		| { kind: 'loading' }
		| { kind: 'answer'; data: AskResponse }
		| { kind: 'error'; status: number; detail?: string }
		| { kind: 'wait-for-check' }
		| { kind: 'check-blocked' };

	let { data } = $props();
	const lang = $derived(data.lang);
	const s = $derived(strings[lang]);
	const canonical = $derived(lang === 'sk' ? `${SITE}sk/` : SITE);

	let question = $state('');
	let invalid = $state(false);
	let busy = $state(false);
	let view = $state<View | null>(null);
	let laws = $state<Law[]>([]);
	let announcement = $state('');
	let lit = $state<number | null>(null);
	/** "?q=...": kept in the address and in the language links, so a question can be shared. */
	let query = $state('');

	let form: HTMLFormElement;
	let textarea: HTMLTextAreaElement;
	let resultSection: HTMLElement;
	let turnstileBox: HTMLDivElement;
	let turnstileWidget: string | null = null;
	/** Whether questions need the bot check's token; unknown until the settings are here. */
	let check: 'unknown' | 'off' | 'on' | 'blocked' = 'unknown';
	let flashTimer: ReturnType<typeof setTimeout> | undefined;

	const sideBySide = $derived(
		view?.kind === 'loading' || (view?.kind === 'answer' && view.data.answer !== null)
	);

	function announce(message: string) {
		// Cleared first, so the same message twice is still read out.
		announcement = '';
		setTimeout(() => (announcement = message), 50);
	}

	function show(next: View) {
		view = next;
		if (next.kind === 'loading') announce(s.loading);
		else if (next.kind === 'error') announce(errorMessage(s, lang, next.status, next.detail));
		else if (next.kind === 'wait-for-check') announce(s.waitForCheck);
		else if (next.kind === 'check-blocked') announce(s.checkBlocked);
		else if (next.data.answer === null) announce(s.notFound);
	}

	// A citation lights up its provision while it is pointed at or focused; a click lights it
	// for a moment as the page scrolls to it.
	function light(n: number | null, flash = false) {
		clearTimeout(flashTimer);
		lit = n;
		if (flash) flashTimer = setTimeout(() => (lit = null), 1600);
	}

	async function submit(event: SubmitEvent) {
		event.preventDefault();
		if (busy) return;
		const text = question.trim();
		invalid = text.length < 3 || text.length > 1000;
		if (invalid) {
			textarea.focus();
			return;
		}

		let token: string | undefined;
		if (check !== 'off') {
			token = turnstileWidget ? window.turnstile?.getResponse(turnstileWidget) : undefined;
			if (!token) {
				show({ kind: check === 'blocked' ? 'check-blocked' : 'wait-for-check' });
				return;
			}
		}

		busy = true;
		query = `?${new URLSearchParams({ q: text })}`;
		goto(resolve(lang === 'sk' ? `sk/${query}` : `${query}`), { shallow: true, replace: true });
		show({ kind: 'loading' });

		const result = await ask(text, token);
		busy = false;
		if (turnstileWidget !== null) window.turnstile?.reset(turnstileWidget); // single-use tokens
		if (result.ok) {
			show({ kind: 'answer', data: result.data });
			await tick();
			resultSection.scrollIntoView({ block: 'start' });
		} else {
			show({ kind: 'error', status: result.status, detail: result.detail });
		}
	}

	function onKeydown(event: KeyboardEvent) {
		if (event.key === 'Enter' && !event.shiftKey && !event.isComposing) {
			event.preventDefault();
			form.requestSubmit();
		}
	}

	function askExample(text: string) {
		if (busy) return;
		question = text;
		form.requestSubmit();
	}

	function loadTurnstile(sitekey: string, askWhenReady: boolean) {
		const script = document.createElement('script');
		script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit';
		script.onload = () => {
			turnstileWidget =
				window.turnstile?.render(turnstileBox, {
					sitekey,
					size: 'flexible',
					language: lang,
					callback: () => {
						if (askWhenReady) form.requestSubmit();
						askWhenReady = false;
					}
				}) ?? null;
		};
		script.onerror = () => {
			check = 'blocked';
			if (askWhenReady) show({ kind: 'check-blocked' });
		};
		document.head.append(script);
	}

	// The prerendered page has the right <html lang>; switching languages in the browser
	// keeps the document, so it is updated here.
	$effect(() => {
		document.documentElement.lang = lang;
	});

	onMount(() => {
		// / is English by default; a visitor who chose Slovak, or whose browser prefers it,
		// goes to /sk/. An explicit /sk/ address is never redirected.
		if (lang === 'en') {
			let saved: string | null = null;
			try {
				saved = localStorage.getItem('lang');
			} catch {
				// Storage can be off.
			}
			if (preferredLanguage(saved, navigator.languages) === 'sk') {
				goto(resolve(`sk/${location.search}`), { replace: true });
			}
		}

		// A shared link (?q=...) asks its question straight away.
		const shared = new URLSearchParams(location.search).get('q');
		if (shared) {
			question = shared;
			query = location.search;
		}

		Promise.all([
			getJSON<Config>('/config', { turnstile_site_key: null }),
			getJSON<Law[]>('/laws', [])
		]).then(([config, lawList]) => {
			laws = lawList;
			check = config.turnstile_site_key ? 'on' : 'off';
			if (config.turnstile_site_key) loadTurnstile(config.turnstile_site_key, Boolean(shared));
			else if (shared) form.requestSubmit();
		});
	});
</script>

<svelte:head>
	<title>{s.title}</title>
	<meta name="description" content={s.description} />
	<link rel="canonical" href={canonical} />
	<link rel="alternate" hreflang="en" href={SITE} />
	<link rel="alternate" hreflang="sk" href="{SITE}sk/" />
	<link rel="alternate" hreflang="x-default" href={SITE} />
	<meta property="og:url" content={canonical} />
	<meta property="og:title" content={s.title} />
	<meta property="og:description" content={s.description} />
	<meta property="og:image:alt" content={s.title} />
	<meta property="og:locale" content={s.ogLocale} />
</svelte:head>

<Masthead {lang} {s} {query} />

<main>
	<section class="ask" aria-labelledby="title">
		<h1 id="title">{s.heading}</h1>
		<p class="lede">{s.lede}</p>

		<form bind:this={form} onsubmit={submit} novalidate>
			<label for="question">{s.label}</label>
			<div class="field">
				<textarea
					bind:this={textarea}
					bind:value={question}
					id="question"
					name="q"
					rows="2"
					minlength="3"
					maxlength="1000"
					required
					aria-invalid={invalid}
					aria-describedby="question-error question-hint question-privacy"
					placeholder={s.placeholder}
					onkeydown={onKeydown}
					oninput={() => {
						if (invalid && question.trim().length >= 3) invalid = false;
					}}></textarea>
				<div class="field-bar">
					<p id="question-hint" class="hint">{s.hint}</p>
					<!-- aria-disabled, not disabled: a disabled button drops the keyboard focus. -->
					<button type="submit" id="ask-button" aria-disabled={busy}>
						<span>{busy ? s.asking : s.ask}</span>
						<Icon name="arrow" />
					</button>
				</div>
			</div>
			<p id="question-error" class="field-error" hidden={!invalid}>
				{invalid ? s.errors[422] : ''}
			</p>
			<p id="question-privacy" class="privacy">{s.privacy}</p>
			<div bind:this={turnstileBox} id="turnstile"></div>
			<div class="examples">
				<span>{s.examples}</span>
				{#each s.exampleQuestions as [exampleLang, example] (example)}
					<button
						type="button"
						class="example"
						lang={exampleLang}
						aria-disabled={busy}
						onclick={() => askExample(example)}
					>
						{example}
					</button>
				{/each}
			</div>
		</form>
		<noscript>
			<p class="notice card error">{s.noScript}</p>
		</noscript>
	</section>

	<section
		bind:this={resultSection}
		class={['result', { 'has-sources': sideBySide }]}
		hidden={!view}
		aria-busy={busy}
	>
		{#if view?.kind === 'loading'}
			<Loading {s} />
		{:else if view?.kind === 'error'}
			<Notice icon="alert" error message={errorMessage(s, lang, view.status, view.detail)} />
		{:else if view?.kind === 'wait-for-check'}
			<Notice icon="info" message={s.waitForCheck} />
		{:else if view?.kind === 'check-blocked'}
			<Notice icon="alert" error message={s.checkBlocked} />
		{:else if view?.kind === 'answer' && view.data.answer === null}
			<Notice icon="help" message={s.notFound}>
				{#if laws.length}
					<small>{s.covers}</small>
					<ul class="chips" lang="sk">
						{#each laws as law (law.number)}<li>{law.name}</li>{/each}
					</ul>
				{/if}
			</Notice>
		{:else if view?.kind === 'answer'}
			<AnswerView data={view.data} {s} {lit} onlight={light} onannounce={announce} />
		{/if}
	</section>
	<p class="visually-hidden" role="status">{announcement}</p>

	<Features {s} />
</main>

<SiteFooter {s} {laws} />
