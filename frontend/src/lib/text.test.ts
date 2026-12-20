import { describe, expect, it } from 'vitest';
import { parseAnswer, parseInline, splitStatute } from './text';

const cited = new Set([1, 2]);

describe('parseInline', () => {
	it('splits bold text and citation markers', () => {
		expect(parseInline('At most **three months** [1].', cited)).toEqual([
			{ kind: 'text', text: 'At most ', bold: false },
			{ kind: 'text', text: 'three months', bold: true },
			{ kind: 'text', text: ' ', bold: false },
			{ kind: 'cite', n: 1 },
			{ kind: 'text', text: '.', bold: false }
		]);
	});

	it('expands a marker with several numbers and drops the ones not cited', () => {
		expect(parseInline('[2, 1, 7]', cited)).toEqual([
			{ kind: 'cite', n: 2 },
			{ kind: 'cite', n: 1 }
		]);
	});

	it('keeps brackets that are not citation markers as text', () => {
		expect(parseInline('see [a]', cited)).toEqual([{ kind: 'text', text: 'see [a]', bold: false }]);
	});
});

describe('parseAnswer', () => {
	it('reads paragraphs, line breaks and lists', () => {
		const blocks = parseAnswer('First line\nsecond line [1].\n\n* one\n- two [2]\n', cited);

		expect(blocks.map((b) => b.kind)).toEqual(['paragraph', 'list']);
		expect(blocks[0].kind === 'paragraph' && blocks[0].lines).toHaveLength(2);
		expect(blocks[1].kind === 'list' && blocks[1].items[1]).toEqual([
			{ kind: 'text', text: 'two ', bold: false },
			{ kind: 'cite', n: 2 }
		]);
	});

	it('treats a block with any plain line as a paragraph', () => {
		expect(parseAnswer('* item\nnot an item', cited)[0].kind).toBe('paragraph');
	});
});

describe('splitStatute', () => {
	it('splits the text at each odsek number', () => {
		expect(splitStatute('(1) Prvý odsek. (2a) Vložený odsek (pozri § 5).')).toEqual([
			{ number: '(1)', text: 'Prvý odsek.' },
			{ number: '(2a)', text: 'Vložený odsek (pozri § 5).' }
		]);
	});

	it('keeps a § without odseky whole', () => {
		expect(splitStatute('Tento zákon nadobúda účinnosť 1. januára.')).toEqual([
			{ number: null, text: 'Tento zákon nadobúda účinnosť 1. januára.' }
		]);
	});
});
