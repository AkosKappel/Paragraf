// Turns the API's plain strings into structure the components render, so no HTML is built
// from text and nothing goes through {@html}.

export type Segment = { kind: 'text'; text: string; bold: boolean } | { kind: 'cite'; n: number };

export type Block =
	{ kind: 'paragraph'; lines: Segment[][] } | { kind: 'list'; items: Segment[][] };

export type Odsek = { number: string | null; text: string };

const INLINE = /(\*\*.+?\*\*|\[\d+(?:\s*,\s*\d+)*\])/;
const LIST_ITEM = /^[*-]\s+/;

/** One line of the model's light markdown: **bold** and [n] or [n, m] citation markers. A
 * number that is not among `cited` is dropped, as the API drops it from the citations. */
export function parseInline(line: string, cited: ReadonlySet<number>): Segment[] {
	return line
		.split(INLINE)
		.filter(Boolean)
		.flatMap((part): Segment[] => {
			if (part.startsWith('**') && part.endsWith('**') && part.length > 4) {
				return [{ kind: 'text', text: part.slice(2, -2), bold: true }];
			}
			const marker = part.match(/^\[([\d,\s]+)\]$/);
			if (marker) {
				return marker[1]
					.split(',')
					.map(Number)
					.filter((n) => cited.has(n))
					.map((n) => ({ kind: 'cite', n }));
			}
			return [{ kind: 'text', text: part, bold: false }];
		});
}

/** The model writes paragraphs separated by blank lines, and lists of "* " or "- " lines. */
export function parseAnswer(text: string, cited: ReadonlySet<number>): Block[] {
	return text
		.trim()
		.split(/\n\s*\n/)
		.map((block) =>
			block
				.split('\n')
				.map((line) => line.trim())
				.filter(Boolean)
		)
		.filter((lines) => lines.length > 0)
		.map((lines): Block =>
			lines.every((line) => LIST_ITEM.test(line))
				? { kind: 'list', items: lines.map((l) => parseInline(l.replace(LIST_ITEM, ''), cited)) }
				: { kind: 'paragraph', lines: lines.map((l) => parseInline(l, cited)) }
		);
}

/** Statute text arrives as one string; each odsek starts with "(1)", "(2)", "(2a)" ... */
export function splitStatute(text: string): Odsek[] {
	return text.split(/\s(?=\(\d+[a-z]?\)\s)/).map((part) => {
		const match = part.match(/^(\(\d+[a-z]?\))\s([\s\S]*)$/);
		return match ? { number: match[1], text: match[2] } : { number: null, text: part };
	});
}
