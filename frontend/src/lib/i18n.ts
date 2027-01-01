// The interface text in English and Slovak. Two languages and one page do not need an i18n
// library: each language is one object of the same shape, and TypeScript keeps them in step.

export type Lang = 'en' | 'sk';

const en = {
	locale: 'en-GB',
	ogLocale: 'en_GB',
	title: 'Paragraf: answers from Slovak law, with the § they rest on',
	description:
		'Ask a question about Slovak law in Slovak or English. Every answer cites the exact provision, and says so when the laws do not cover the question.',
	language: 'Language',
	heading: 'Ask about Slovak law.',
	lede: 'Answers come only from six Slovak laws, and every claim points to the § it rests on. When the laws do not cover a question, Paragraf says so instead of guessing.',
	label: 'Your question, in Slovak or English',
	placeholder: 'Ako dlho môže trvať skúšobná doba?',
	hint: 'Enter asks, Shift+Enter starts a new line.',
	privacy:
		'Your question is sent to Google Gemini, which writes the answer. Leave out personal details.',
	ask: 'Ask',
	asking: 'Asking',
	examples: 'Or try:',
	exampleQuestions: [
		['en', 'How long can a probation period be?'],
		['sk', 'Koľko dní dovolenky mi patrí?'],
		['en', 'Can I return something I bought online?']
	] as [Lang, string][],
	waitForCheck: 'Wait for the check below the question to finish, then ask again.',
	checkBlocked:
		'The bot check could not load. Allow challenges.cloudflare.com in your ad or script blocker, then reload the page.',
	loading: 'Reading the laws.',
	loadingDetail: 'An answer takes 5 to 20 seconds.',
	notFound: 'The laws Paragraf knows do not answer this question.',
	covers: 'It only covers these laws:',
	answer: 'Answer',
	sourceCount: (count: number) => (count === 1 ? '1 source' : `${count} sources`),
	sources: (count: number): string =>
		count === 1 ? 'The provision it rests on' : 'The provisions it rests on',
	source: (n: number) => `Source ${n}`,
	showWhole: (label: string) => `Show the whole ${label}`,
	showLess: 'Show less',
	openSlovLex: 'Open on Slov-Lex',
	newTab: '(opens in a new tab)',
	copyLink: 'Copy link',
	copied: 'Link copied.',
	errors: {
		0: 'Paragraf could not be reached. Check your connection and ask again.',
		// For answers without a message of their own, such as nginx's.
		403: 'The bot check failed. Reload the page and try again.',
		422: 'Write a question of 3 to 1,000 characters.',
		429: 'Too many questions. Try again in a few minutes.',
		503: 'Paragraf is busy or being updated. Try again later.'
	} as Record<number, string>,
	serverError: (status: number) => `The server answered ${status}.`,
	version: (date: string) => `version of ${date}`,
	laws: 'Laws covered',
	featuresTitle: 'How Paragraf answers',
	citesTitle: 'Every claim cites its §',
	citesText: 'Each answer points to the provisions it comes from, shown in full beside it.',
	refusesTitle: 'Says when it does not know',
	refusesText:
		'When the six laws do not cover a question, you get a plain "not covered" instead of a guess.',
	languagesTitle: 'Slovak or English',
	languagesText:
		'Ask in either language and the answer follows it. The cited text stays in the official Slovak.',
	disclaimer: [
		'Not legal advice. The text comes from ',
		'Slov-Lex',
		', the official collection of Slovak laws, in the versions listed here. Answers are written by a language model from that text, so check the cited provision before you rely on one.'
	],
	sourceCode: 'Source code on GitHub',
	apiDocs: 'API documentation',
	noScript: 'Paragraf needs JavaScript to ask its API.'
};

export type Strings = typeof en;

const sk: Strings = {
	locale: 'sk-SK',
	ogLocale: 'sk_SK',
	title: 'Paragraf: odpovede zo slovenských zákonov s paragrafom, o ktorý sa opierajú',
	description:
		'Opýtajte sa na slovenské právo po slovensky alebo po anglicky. Každá odpoveď cituje presné ustanovenie, a keď zákony otázku nepokrývajú, Paragraf to povie.',
	language: 'Jazyk',
	heading: 'Opýtajte sa na slovenské právo.',
	lede: 'Odpovede pochádzajú iba zo šiestich slovenských zákonov a každé tvrdenie odkazuje na paragraf, o ktorý sa opiera. Keď zákony otázku nepokrývajú, Paragraf to povie namiesto hádania.',
	label: 'Vaša otázka, po slovensky alebo po anglicky',
	placeholder: 'Aká je výpovedná doba, keď dám výpoveď?',
	hint: 'Enter otázku odošle, Shift+Enter začne nový riadok.',
	privacy:
		'Vaša otázka sa odosiela službe Google Gemini, ktorá napíše odpoveď. Neuvádzajte v nej osobné údaje.',
	ask: 'Opýtať sa',
	asking: 'Pýtam sa',
	examples: 'Alebo skúste:',
	exampleQuestions: [
		['sk', 'Ako dlho môže trvať skúšobná doba?'],
		['sk', 'Koľko dní dovolenky mi patrí?'],
		['sk', 'Môžem vrátiť tovar kúpený cez internet?']
	],
	waitForCheck: 'Počkajte, kým sa dokončí overenie pod otázkou, a opýtajte sa znova.',
	checkBlocked:
		'Overenie, že nie ste robot, sa nenačítalo. Povoľte challenges.cloudflare.com v blokovaní reklám alebo skriptov a obnovte stránku.',
	loading: 'Čítam zákony.',
	loadingDetail: 'Odpoveď trvá 5 až 20 sekúnd.',
	notFound: 'Zákony, ktoré Paragraf pozná, na túto otázku neodpovedajú.',
	covers: 'Pozná iba tieto zákony:',
	answer: 'Odpoveď',
	sourceCount: (count) => `${count} ${count === 1 ? 'zdroj' : count < 5 ? 'zdroje' : 'zdrojov'}`,
	sources: (count) =>
		count === 1 ? 'Ustanovenie, o ktoré sa opiera' : 'Ustanovenia, o ktoré sa opiera',
	source: (n) => `Zdroj ${n}`,
	showWhole: (label) => `Zobraziť celý ${label}`,
	showLess: 'Zobraziť menej',
	openSlovLex: 'Otvoriť na Slov-Lexe',
	newTab: '(otvorí sa na novej karte)',
	copyLink: 'Kopírovať odkaz',
	copied: 'Odkaz je skopírovaný.',
	// The API's messages are English, so Slovak has its own per status code.
	errors: {
		0: 'Paragraf je nedostupný. Skontrolujte pripojenie a opýtajte sa znova.',
		400: 'Jazykový model na túto otázku odmietol odpovedať. Skúste ju položiť inak.',
		403: 'Overenie, že nie ste robot, zlyhalo. Obnovte stránku a skúste to znova.',
		422: 'Napíšte otázku s dĺžkou 3 až 1 000 znakov.',
		429: 'Príliš veľa otázok. Skúste to znova neskôr.',
		503: 'Jazykový model alebo databáza sú práve nedostupné. Skúste to znova neskôr.'
	},
	serverError: (status) => `Server odpovedal kódom ${status}.`,
	version: (date) => `znenie k ${date}`,
	laws: 'Zákony, ktoré Paragraf pozná',
	featuresTitle: 'Ako Paragraf odpovedá',
	citesTitle: 'Každé tvrdenie cituje paragraf',
	citesText:
		'Každá odpoveď odkazuje na ustanovenia, z ktorých vychádza, a tie sú celé zobrazené vedľa nej.',
	refusesTitle: 'Povie, keď nevie',
	refusesText: 'Keď šesť zákonov otázku nepokrýva, Paragraf to jasne povie namiesto hádania.',
	languagesTitle: 'Po slovensky aj po anglicky',
	languagesText:
		'Pýtajte sa v ktoromkoľvek z jazykov, odpoveď príde v rovnakom. Citovaný text ostáva v oficiálnej slovenčine.',
	disclaimer: [
		'Nejde o právne poradenstvo. Text pochádza zo ',
		'Slov-Lexu',
		', oficiálnej zbierky slovenských zákonov, v uvedených zneniach. Odpovede píše jazykový model z tohto textu, preto si citované ustanovenie pred použitím overte.'
	],
	sourceCode: 'Zdrojový kód na GitHube',
	apiDocs: 'Dokumentácia API',
	noScript: 'Paragraf potrebuje na otázky JavaScript.'
};

export const strings: Record<Lang, Strings> = { en, sk };

/** The language a visitor of / should see: their earlier choice, else their browser's. */
export function preferredLanguage(saved: string | null, browser: readonly string[]): Lang {
	if (saved === 'en' || saved === 'sk') return saved;
	// Czech readers get Slovak: closer to them than English.
	return browser.some((tag) => /^(sk|cs)\b/i.test(tag)) ? 'sk' : 'en';
}

/** An error to show: the API's own message in English, a fixed one per status otherwise. */
export function errorMessage(s: Strings, lang: Lang, status: number, detail?: string): string {
	if (lang === 'en' && detail) return detail;
	// 502 and 504 come from the proxy: the app is down or took too long.
	return s.errors[status === 502 || status === 504 ? 503 : status] ?? s.serverError(status);
}
