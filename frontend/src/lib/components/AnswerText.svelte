<script lang="ts">
	import type { Strings } from '#lib/i18n.js';
	import { parseAnswer, type Segment } from '#lib/text.js';

	let {
		text,
		cited,
		lang,
		s,
		onlight
	}: {
		text: string;
		cited: ReadonlySet<number>;
		lang: string;
		s: Strings;
		/** A cited source to light up, or null to turn it off; `flash` lights it briefly. */
		onlight: (n: number | null, flash?: boolean) => void;
	} = $props();

	const blocks = $derived(parseAnswer(text, cited));
</script>

{#snippet line(segments: Segment[])}
	{#each segments as segment, i (i)}
		{#if segment.kind === 'cite'}
			<a
				class="cite"
				href="#source-{segment.n}"
				aria-label={s.source(segment.n)}
				onmouseenter={() => onlight(segment.n)}
				onmouseleave={() => onlight(null)}
				onfocus={() => onlight(segment.n)}
				onblur={() => onlight(null)}
				onclick={() => onlight(segment.n, true)}
			>
				{segment.n}
			</a>
		{:else if segment.bold}
			<strong>{segment.text}</strong>
		{:else}
			{segment.text}
		{/if}
	{/each}
{/snippet}

<div class="answer-text" {lang}>
	{#each blocks as block, i (i)}
		{#if block.kind === 'list'}
			<ul>
				{#each block.items as item, j (j)}
					<li>{@render line(item)}</li>
				{/each}
			</ul>
		{:else}
			<p>
				{#each block.lines as segments, j (j)}
					{#if j > 0}<br />{/if}{@render line(segments)}
				{/each}
			</p>
		{/if}
	{/each}
</div>
