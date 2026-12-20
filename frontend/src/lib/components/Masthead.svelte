<script lang="ts">
	import { resolve } from '$app/paths';
	import type { Lang, Strings } from '#lib/i18n.js';

	// `query` keeps the question in the address when the language changes.
	let { lang, s, query }: { lang: Lang; s: Strings; query: string } = $props();

	const languages: { code: Lang; label: string; name: string; path: '' | 'sk/' }[] = [
		{ code: 'en', label: 'EN', name: 'English', path: '' },
		{ code: 'sk', label: 'SK', name: 'Slovensky', path: 'sk/' }
	];

	function remember(code: Lang) {
		try {
			localStorage.setItem('lang', code);
		} catch {
			// Storage can be off; the choice then lasts for this visit only.
		}
	}
</script>

<header class="masthead">
	<a class="brand" href={resolve('/[[lang=lang]]', { lang: lang === 'sk' ? 'sk' : undefined })}>
		<span class="brand-mark" aria-hidden="true">§</span>Paragraf
	</a>
	<nav class="languages" aria-label={s.language}>
		{#each languages as language (language.code)}
			<a
				href={resolve(`${language.path}${query}`)}
				hreflang={language.code}
				lang={language.code}
				aria-label={language.name}
				aria-current={language.code === lang}
				data-sveltekit-noscroll
				data-sveltekit-keepfocus
				onclick={() => remember(language.code)}
			>
				{language.label}
			</a>
		{/each}
	</nav>
</header>
