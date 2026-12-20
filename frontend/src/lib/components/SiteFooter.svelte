<script lang="ts">
	import type { Law } from '#lib/api.js';
	import type { Strings } from '#lib/i18n.js';
	import Icon from './Icon.svelte';

	let { s, laws }: { s: Strings; laws: Law[] } = $props();

	const date = $derived(new Intl.DateTimeFormat(s.locale, { dateStyle: 'long' }));
	const [before, linkText, after] = $derived(s.disclaimer);
</script>

<footer class="colophon">
	<div class="disclaimer">
		<Icon name="info" />
		<p>{before}<a href="https://www.slov-lex.sk/">{linkText}</a>{after}</p>
	</div>
	<div class="laws-block">
		<h2 class="eyebrow">{s.laws}</h2>
		<ul class="laws">
			{#each laws as law (law.number)}
				<li>
					<a href={law.url} rel="external" lang="sk">{law.name}</a>
					<small>{law.number} Z. z., {s.version(date.format(new Date(law.version)))}</small>
				</li>
			{/each}
		</ul>
	</div>
	<p class="project">
		<a href="https://github.com/AkosKappel/Paragraf">{s.sourceCode}</a> ·
		<a href="/docs" rel="external">{s.apiDocs}</a>
	</p>
</footer>
