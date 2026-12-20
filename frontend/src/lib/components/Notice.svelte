<script lang="ts">
	import type { Snippet } from 'svelte';
	import Icon from './Icon.svelte';

	let {
		icon,
		message,
		error = false,
		children
	}: {
		icon: 'alert' | 'help' | 'info';
		message: string;
		error?: boolean;
		children?: Snippet;
	} = $props();
</script>

<div class={['notice card rise', { error }]}>
	<Icon name={icon} />
	<div>
		{message}
		{@render children?.()}
	</div>
</div>
