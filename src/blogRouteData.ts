import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { BLOG, isBlogPath, isIndexableBlogPath } from './blog.mjs';

// Blog adjustments on top of starlight-blog. Runs after the plugin's own middleware
// (registered with order 'post' in astro.config.mjs) because the plugin replaces the
// sidebar on blog pages. Posts are English only — see src/blog.mjs.
export const onRequest = defineRouteMiddleware((context) => {
	const route = context.locals.starlightRoute;
	const { pathname } = context.url;
	const abs = (p: string) => new URL(p, context.site ?? context.url).href;
	const link = (label: string, href: string) =>
		({ type: 'link', label, href, isCurrent: false, badge: undefined, attrs: {} }) as const;

	// The plugin advertises its feed at /blog/rss.xml, but with locale-prefixed URLs
	// the feed is built at /en/blog/rss.xml. Point the <link> at the real file.
	const feed = route.head.find((h) => h.tag === 'link' && h.attrs?.type === 'application/rss+xml');
	if (feed?.attrs) feed.attrs.href = abs(BLOG.feed);

	if (!isBlogPath(pathname)) {
		// Added here rather than in the shared sidebar config so it never shows, or
		// turns up as a previous/next link, on Azerbaijani pages.
		if (route.lang === 'en') route.sidebar.push(link(BLOG.title.en, BLOG.root));
		return;
	}

	// The plugin's blog sidebar lists posts and tags only. Keep a way into the rest of
	// the site for people who land on a post.
	const isEn = route.lang === 'en';
	route.sidebar.push(
		link(isEn ? 'Projects' : 'Layihələr', `/${route.lang}/projects/`),
		link(isEn ? 'Choose a course' : 'Kurs seç', `/${route.lang}/courses/`),
		link(isEn ? 'About' : 'Haqqında', `/${route.lang}/about/`)
	);

	if (!isIndexableBlogPath(pathname)) {
		route.head.push({ tag: 'meta', attrs: { name: 'robots', content: 'noindex, follow' } });
		// Keep the /az/ copies out of the site's own search too. New objects: the entry
		// is shared with the English page.
		if (!isEn) route.entry = { ...route.entry, data: { ...route.entry.data, pagefind: false } };
		return;
	}

	// The /az/ copy is noindexed, so don't offer it to search engines as a translation.
	route.head = route.head.filter((h) => !(h.tag === 'link' && h.attrs?.hreflang === 'az'));

	if (pathname === BLOG.root) {
		for (const h of route.head) {
			if (h.tag === 'meta' && (h.attrs?.name === 'description' || h.attrs?.property === 'og:description')) {
				h.attrs.content = BLOG.description;
			}
		}
		return;
	}

	const { title, description, date, lastUpdated } = route.entry.data;
	route.head.push({
		tag: 'script',
		attrs: { type: 'application/ld+json' },
		content: JSON.stringify({
			'@context': 'https://schema.org',
			'@type': 'BlogPosting',
			headline: title,
			description,
			url: abs(pathname),
			image: abs('/og/default.png'),
			datePublished: date?.toISOString(),
			dateModified: (lastUpdated instanceof Date ? lastUpdated : date)?.toISOString(),
			inLanguage: 'en',
			author: { '@type': 'Person', '@id': abs('/') + '#person', name: 'Rufat Malikov', url: abs('/') },
		}),
	});
});
