// The Paragraf HTTP API, as the page uses it. Types mirror the Pydantic models in api.py.

import type { Lang } from './i18n';

export type Source = {
	/** Position among the retrieved sources; [n] in the answer. */
	n: number;
	law: string;
	law_name: string;
	label: string;
	heading: string;
	url: string;
	text: string;
};

export type AskResponse = {
	/** Null when the sources do not cover the question. */
	answer: string | null;
	citations: Source[];
	language: Lang;
};

export type Law = { number: string; name: string; version: string; url: string };

export type Config = { turnstile_site_key: string | null };

export type AskResult =
	{ ok: true; data: AskResponse } | { ok: false; status: number; detail?: string };

export async function getJSON<T>(path: string, fallback: T): Promise<T> {
	try {
		const response = await fetch(path);
		return response.ok ? ((await response.json()) as T) : fallback;
	} catch {
		return fallback;
	}
}

/** Status 0 means the API could not be reached. */
export async function ask(question: string, turnstileToken?: string): Promise<AskResult> {
	const headers: Record<string, string> = { 'Content-Type': 'application/json' };
	if (turnstileToken) headers['X-Turnstile-Token'] = turnstileToken;
	try {
		const response = await fetch('/ask', {
			method: 'POST',
			headers,
			body: JSON.stringify({ question })
		});
		const body = await response.json().catch(() => ({}));
		// FastAPI describes refused input as a list, which is not for people.
		return response.ok
			? { ok: true, data: body as AskResponse }
			: {
					ok: false,
					status: response.status,
					detail: typeof body.detail === 'string' ? body.detail : undefined
				};
	} catch {
		return { ok: false, status: 0 };
	}
}
