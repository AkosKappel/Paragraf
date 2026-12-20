import { defineParams } from '@sveltejs/kit/params';

// English lives at /, Slovak at /sk/.
export const params = defineParams({
	lang: (param) => (param === 'sk' ? 'sk' : undefined)
});
