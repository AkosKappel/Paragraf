<script lang="ts">
	import type { AskResponse } from '#lib/api.js';
	import type { Strings } from '#lib/i18n.js';
	import { onMount } from 'svelte';
	import AnswerText from './AnswerText.svelte';
	import Icon from './Icon.svelte';
	import Provision from './Provision.svelte';

	let {
		data,
		s,
		lit,
		onlight,
		onannounce
	}: {
		data: AskResponse;
		s: Strings;
		lit: number | null;
		onlight: (n: number | null, flash?: boolean) => void;
		onannounce: (message: string) => void;
	} = $props();

	let heading: HTMLHeadingElement;
	let copied = $state(false);
	let canCopy = $state(false);

	const cited = $derived(new Set(data.citations.map((c) => c.n)));
	const sources = $derived([...data.citations].sort((a, b) => a.n - b.n));

	// A new answer takes the focus, so a screen reader starts reading here; a language switch
	// keeps this component and so the reader's place.
	onMount(() => {
		canCopy = Boolean(navigator.clipboard);
		heading.focus({ preventScroll: true });
	});

	async function copyLink() {
		try {
			await navigator.clipboard.writeText(location.href);
			copied = true;
			onannounce(s.copied);
			setTimeout(() => (copied = false), 2000);
		} catch {
			// Clipboard refused (permissions); the address bar still has the link.
		}
	}
</script>

<section class="answer card rise" aria-labelledby="answer-title">
	<div class="card-head">
		<h2 id="answer-title" class="eyebrow" tabindex="-1" bind:this={heading}>{s.answer}</h2>
		<span class="badge">{s.sourceCount(sources.length)}</span>
	</div>
	<AnswerText text={data.answer ?? ''} {cited} lang={data.language} {s} {onlight} />
	{#if canCopy}
		<div class="card-foot">
			<button type="button" class="copy-link" onclick={copyLink}>
				<Icon name="link" /><span>{copied ? s.copied : s.copyLink}</span>
			</button>
		</div>
	{/if}
</section>
<section class="sources" aria-labelledby="sources-title">
	<div class="sources-head rise">
		<h2 id="sources-title" class="eyebrow">{s.sources(sources.length)}</h2>
	</div>
	{#each sources as source, i (source.n)}
		<Provision {source} {s} lit={lit === source.n} index={i} />
	{/each}
</section>
