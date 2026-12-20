<script lang="ts">
	import type { Source } from '#lib/api.js';
	import type { Strings } from '#lib/i18n.js';
	import { splitStatute } from '#lib/text.js';
	import { onMount } from 'svelte';
	import Icon from './Icon.svelte';

	let { source, s, lit, index }: { source: Source; s: Strings; lit: boolean; index: number } =
		$props();

	let article: HTMLElement;
	let statute: HTMLDivElement;
	let measured = $state(false);
	let collapsible = $state(false);
	let open = $state(false);

	const odseky = $derived(splitStatute(source.text));

	// Collapse only a § that hides a good part of itself; a few hidden lines just annoy.
	onMount(() => {
		collapsible = statute.scrollHeight > statute.clientHeight + 160;
		measured = true;
	});

	function toggle() {
		open = !open;
		if (!open) article.scrollIntoView({ block: 'nearest' });
	}
</script>

<!-- The statute is Slovak whatever the page language, so screen readers get lang="sk". -->
<article
	bind:this={article}
	class={['provision card rise', { lit }]}
	id="source-{source.n}"
	aria-labelledby="source-{source.n}-title"
	style:animation-delay="{Math.min(index, 3) * 60}ms"
>
	<header class="provision-head">
		<!-- Matches the [n] chip in the answer, so the eye can pair them. -->
		<span class="provision-n" aria-hidden="true">{source.n}</span>
		<div>
			<h3 id="source-{source.n}-title">
				<span class="visually-hidden">{s.source(source.n)}:</span>
				<span lang="sk"><span class="section">{source.label}</span> {source.heading}</span>
			</h3>
			<p class="law" lang="sk">{source.law_name} · {source.law} Z. z.</p>
		</div>
	</header>
	<div
		bind:this={statute}
		class={['statute', { open: open || (measured && !collapsible) }]}
		id="statute-{source.n}"
		lang="sk"
	>
		{#each odseky as odsek, i (i)}
			<p>
				{#if odsek.number}<span class="odsek">{odsek.number}</span>{/if}{odsek.text}
			</p>
		{/each}
	</div>
	<div class="provision-actions">
		{#if collapsible}
			<button
				type="button"
				class="more"
				aria-expanded={open}
				aria-controls="statute-{source.n}"
				onclick={toggle}
			>
				<span>{open ? s.showLess : s.showWhole(source.label)}</span>
				<Icon name="chevron" />
			</button>
		{/if}
		<a href={source.url} target="_blank" rel="noopener external">
			{s.openSlovLex}<Icon name="external" /><span class="visually-hidden">{s.newTab}</span>
		</a>
	</div>
</article>
