<script lang="ts">
	import type { Strings } from '#lib/i18n.js';
	import Icon from './Icon.svelte';

	let { s }: { s: Strings } = $props();
</script>

<section class="features" aria-labelledby="features-title">
	<h2 id="features-title" class="visually-hidden">{s.featuresTitle}</h2>
	<ul>
		<li>
			<span class="feature-icon" aria-hidden="true">§</span>
			<h3>{s.citesTitle}</h3>
			<p>{s.citesText}</p>
		</li>
		<li>
			<span class="feature-icon"><Icon name="help" /></span>
			<h3>{s.refusesTitle}</h3>
			<p>{s.refusesText}</p>
		</li>
		<li>
			<span class="feature-icon"><Icon name="globe" /></span>
			<h3>{s.languagesTitle}</h3>
			<p>{s.languagesText}</p>
		</li>
	</ul>
</section>
