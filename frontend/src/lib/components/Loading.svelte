<script lang="ts">
	import type { Strings } from '#lib/i18n.js';

	let { s }: { s: Strings } = $props();
</script>

<!-- The shape of the answer to come, so nothing jumps when it arrives. -->
{#snippet lines(widths: number[])}
	{#each widths as width, i (i)}
		<span class="skeleton" style:width="{width}%"></span>
	{/each}
{/snippet}

<div class="answer card" aria-hidden="true">
	<span class="skeleton title"></span>
	{@render lines([100, 94, 97, 60])}
</div>
<div>
	<p class="loading-note"><strong>{s.loading}</strong> {s.loadingDetail}</p>
	<div aria-hidden="true">
		{#each [0, 1] as i (i)}
			<div class="provision card">
				{@render lines([40, 25])}<br />{@render lines([100, 96, 98, 70])}
			</div>
		{/each}
	</div>
</div>
