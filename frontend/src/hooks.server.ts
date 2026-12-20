import type { Handle } from '@sveltejs/kit/hooks';

// Runs while prerendering: each page's <html lang> follows its route.
export const handle: Handle = ({ event, resolve }) =>
	resolve(event, {
		transformPageChunk: ({ html }) =>
			html.replace('%paragraf.lang%', event.params.lang === 'sk' ? 'sk' : 'en')
	});
