import { describe, expect, it } from 'vitest';
import { errorMessage, preferredLanguage, strings } from './i18n';

describe('preferredLanguage', () => {
	it('follows an earlier choice first', () => {
		expect(preferredLanguage('en', ['sk-SK'])).toBe('en');
		expect(preferredLanguage('sk', ['en-US'])).toBe('sk');
	});

	it('picks Slovak for Slovak and Czech browsers, English otherwise', () => {
		expect(preferredLanguage(null, ['de-DE', 'cs'])).toBe('sk');
		expect(preferredLanguage('fr', ['en-GB', 'skr'])).toBe('en');
	});
});

describe('errorMessage', () => {
	it("shows the API's message in English and a fixed one in Slovak", () => {
		expect(errorMessage(strings.en, 'en', 429, 'Try again in 5 min.')).toBe('Try again in 5 min.');
		expect(errorMessage(strings.sk, 'sk', 429, 'Try again in 5 min.')).toBe(strings.sk.errors[429]);
		expect(errorMessage(strings.sk, 'sk', 500)).toBe('Server odpovedal kódom 500.');
	});

	it('explains answers that carry no message, in both languages', () => {
		for (const [lang, s] of Object.entries(strings)) {
			for (const status of [403, 422, 429, 502, 503, 504]) {
				expect(errorMessage(s, lang as 'en' | 'sk', status)).not.toBe(s.serverError(status));
			}
		}
	});
});

describe('Slovak source count', () => {
	it('uses the right plural', () => {
		expect([1, 3, 5].map(strings.sk.sourceCount)).toEqual(['1 zdroj', '3 zdroje', '5 zdrojov']);
	});
});
