import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vitest/config';

// The API (uvicorn on port 8000) serves these; in development Vite passes them through.
const api = 'http://127.0.0.1:8000';
const apiPaths = ['/ask', '/search', '/laws', '/config', '/docs', '/openapi.json', '/mcp'];

export default defineConfig({
	plugins: [
		sveltekit({
			compilerOptions: { runes: true },
			// Every page is prerendered into the Python package, which FastAPI serves as static
			// files: no Node server in production.
			adapter: adapter({ pages: '../backend/src/paragraf/web' }),
			// Written into each page as a <meta> tag with the hashes of its inline scripts. The
			// rules a <meta> tag cannot carry (framing) are headers in deploy/nginx.
			csp: {
				mode: 'hash',
				directives: {
					'script-src': ['self', 'https://challenges.cloudflare.com'],
					'object-src': ['none'],
					'base-uri': ['self']
				}
			}
		})
	],
	server: {
		proxy: Object.fromEntries(apiPaths.map((path) => [path, api]))
	},
	test: {
		expect: { requireAssertions: true },
		include: ['src/**/*.test.ts']
	}
});
