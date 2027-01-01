// Blog settings shared by astro.config.mjs (plugin + sitemap), the header link and
// src/blogRouteData.ts.
//
// Posts are English only. Starlight still builds an /az/ copy of every post and tag
// page (English text in the Azerbaijani layout), so the language toggle never hits a
// 404, but those copies stay out of the navigation, the sitemap and search engines.
const SEGMENT = '/blog/';
const EN_ROOT = `/en${SEGMENT}`;

export const BLOG = {
	root: EN_ROOT,
	feed: `${EN_ROOT}rss.xml`,
	title: { en: 'Blog', az: 'Bloq' },
	description: 'Case studies by Rufat Malikov on building and testing real projects: test automation, Playwright and AI-assisted QA.',
};

const toPath = (pathOrUrl) => new URL(pathOrUrl, 'https://rufatmalikov.com').pathname;

export const isBlogPath = (pathOrUrl) => /^\/[a-z]{2}\/blog\//.test(toPath(pathOrUrl));

// Only English posts and the English post list are worth indexing. Tag and
// "older posts" pages repeat the same previews.
export const isIndexableBlogPath = (pathOrUrl) => {
	const path = toPath(pathOrUrl);
	return path.startsWith(EN_ROOT) && !/^(tags\/|authors\/|\d+\/?$)/.test(path.slice(EN_ROOT.length));
};
