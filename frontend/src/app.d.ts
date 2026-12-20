// See https://svelte.dev/docs/kit/types#app.d.ts
declare global {
	/** Cloudflare Turnstile, loaded on demand when the API names a site key. */
	interface Window {
		turnstile?: {
			render(
				container: HTMLElement,
				options: { sitekey: string; size: string; language: string; callback: () => void }
			): string;
			getResponse(widget: string): string | undefined;
			reset(widget: string): void;
		};
	}
}

export {};
