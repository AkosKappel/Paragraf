import type { Lang } from '#lib/i18n.js';
import type { EntryGenerator, PageLoad } from './$types';

export const entries: EntryGenerator = () => [{ lang: 'sk' }];

export const load: PageLoad = ({ params }) => ({ lang: (params.lang ?? 'en') as Lang });
