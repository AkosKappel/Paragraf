<script lang="ts">
	// Line icons on a 24 px grid; size and colour come from CSS (.icon, currentColor).
	type Name = 'alert' | 'arrow' | 'chevron' | 'external' | 'globe' | 'help' | 'info' | 'link';

	let { name }: { name: Name } = $props();
</script>

<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">
	{#if name === 'alert'}
		<path d="M12 3.5 2.5 20h19L12 3.5Z" /><path d="M12 10v4.5M12 17.3h.01" />
	{:else if name === 'arrow'}
		<path d="M5 12h14M13 6l6 6-6 6" />
	{:else if name === 'chevron'}
		<path d="m6 9 6 6 6-6" />
	{:else if name === 'external'}
		<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5" />
	{:else if name === 'globe'}
		<circle cx="12" cy="12" r="9" /><path
			d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"
		/>
	{:else if name === 'help'}
		<circle cx="12" cy="12" r="9" /><path
			d="M9.5 9.2a2.6 2.6 0 0 1 5 .9c0 1.7-2.5 2.2-2.5 3.9M12 17.2h.01"
		/>
	{:else if name === 'info'}
		<circle cx="12" cy="12" r="9" /><path d="M12 11v5M12 7.8h.01" />
	{:else if name === 'link'}
		<path
			d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"
		/>
	{/if}
</svg>
