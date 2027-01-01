import { test, expect } from '@playwright/test';

const pagesThatLoad = [
	{ path: '/en/', name: 'home (en)' },
	{ path: '/az/', name: 'home (az)' },
	{ path: '/en/about/', name: 'about (en)' },
	{ path: '/az/about/', name: 'about (az)' },
	{ path: '/en/projects/', name: 'projects (en)' },
	{ path: '/az/projects/', name: 'projects (az)' },
	{ path: '/en/playwright/', name: 'playwright (en)' },
	{ path: '/en/course/', name: 'course overview (en)' },
	{ path: '/az/course/', name: 'course overview (az)' },
	{ path: '/en/course/module-0/', name: 'course module 0 (en)' },
	{ path: '/az/course/module-0/', name: 'course module 0 (az)' },
	{ path: '/resume/', name: 'resume' },
];

for (const p of pagesThatLoad) {
	test(`${p.name} loads with content`, async ({ page }) => {
		const resp = await page.goto(p.path);
		expect(resp?.status(), `HTTP status for ${p.path}`).toBeLessThan(400);
		// Assert the accessible top-level heading, not the first <h1> in the DOM:
		// the splash homepage keeps Starlight's title <h1 id="_top"> in the markup
		// but hidden (the hero supplies the real, visible h1), so a role query —
		// which skips the display:none duplicate — is the robust check on every page.
		await expect(page.getByRole('heading', { level: 1 }).first()).toBeVisible();
	});
}

test('apex redirects to a locale home', async ({ page }) => {
	await page.goto('/');
	await expect(page).toHaveURL(/\/(en|az)\//);
});

test('home hero CTA links to the course overview', async ({ page }) => {
	await page.goto('/en/');
	const cta = page.getByRole('link', { name: /start the playwright course/i });
	await expect(cta).toHaveAttribute('href', '/en/course/');
});

test('projects page groups entries and lists them in importance order', async ({ page }) => {
	await page.goto('/en/projects/');

	// Three labeled groups, in order.
	const groups = await page.locator('.sl-markdown-content h2').allInnerTexts();
	const expectedGroups = ['QA & testing tools', 'Study apps', 'Client websites'];
	expect(groups).toHaveLength(expectedGroups.length);
	expectedGroups.forEach((name, i) => {
		expect(groups[i]).toContain(name);
	});

	// Individual projects (h3) in importance order within the groups.
	const projects = await page.locator('.sl-markdown-content h3').allInnerTexts();
	const expectedOrder = [
		'BrauzerLab',
		'TestMarket Lab',
		'SDET Interview Trainer',
		'AI Chatbot QA',
		'Exam Helper',
		'Study Quiz',
		'Quiz Formatter',
		'Grade 5 Math',
		'Universal Appliances Repair',
		'RMC Tow',
	];
	expect(projects).toHaveLength(expectedOrder.length);
	expectedOrder.forEach((name, i) => {
		expect(projects[i]).toContain(name);
	});
});

test('no "launching soon" copy remains (en + az projects)', async ({ page }) => {
	await page.goto('/en/projects/');
	await expect(page.getByText(/launching soon/i)).toHaveCount(0);
	await page.goto('/az/projects/');
	await expect(page.getByText(/tezliklə işə düşür/i)).toHaveCount(0);
});

test.describe('blog (English posts only)', () => {
	test('is linked from English pages and not from Azerbaijani ones', async ({ page }) => {
		await page.goto('/en/about/');
		await expect(page.locator('header .blog-link')).toBeVisible();
		await expect(page.locator('#starlight__sidebar a[href="/en/blog/"]')).toHaveCount(1);
		await page.goto('/az/about/');
		await expect(page.locator('a[href$="/blog/"]')).toHaveCount(0);
	});

	test('on a phone the home page links the blog from the page, not the header', async ({ page }) => {
		await page.setViewportSize({ width: 375, height: 800 });
		await page.goto('/en/');
		await expect(page.locator('header .blog-link')).toBeHidden();
		await expect(page.locator('.also a[href="/en/blog/"]')).toBeVisible();
	});

	test('the list shows a heading and dated posts, and a post opens from it', async ({ page }) => {
		await page.goto('/en/blog/');
		await expect(page.getByRole('heading', { level: 1, name: 'Blog' })).toBeVisible();
		const first = page.locator('.posts article').first();
		await expect(first.locator('time').first()).toBeVisible();
		const link = first.getByRole('heading', { level: 2 }).getByRole('link');
		const title = (await link.innerText()).trim();
		await link.click();
		await expect(page.getByRole('heading', { level: 1, name: title })).toBeVisible();
		await expect(page.locator('.sl-markdown-content time').first()).toBeVisible();
		await expect(page.locator('meta[name="robots"]')).toHaveCount(0);
	});

	test('the advertised feed exists and lists the posts', async ({ page, request }) => {
		await page.goto('/en/blog/');
		const href = await page.locator('link[type="application/rss+xml"]').getAttribute('href');
		const feed = await request.get(new URL(href!).pathname);
		expect(feed.status()).toBe(200);
		const posts = await page.locator('.posts article').count();
		expect((await feed.text()).split('<item>').length - 1).toBeGreaterThanOrEqual(posts);
	});

	test('Azerbaijani copies and tag pages stay out of search', async ({ page, request }) => {
		await page.goto('/en/blog/');
		const post = await page.locator('.posts article h2 a').first().getAttribute('href');
		const tag = await page.locator('.posts article a[href*="/blog/tags/"]').first().getAttribute('href');
		for (const path of ['/az/blog/', post!.replace('/en/', '/az/'), tag!]) {
			const resp = await page.goto(path);
			expect(resp?.status(), path).toBe(200);
			await expect(page.locator('meta[name="robots"]'), path).toHaveAttribute('content', /noindex/);
		}
		const sitemap = await (await request.get('/sitemap-0.xml')).text();
		expect(sitemap).toContain(post!);
		expect(sitemap).not.toContain('/az/blog/');
		expect(sitemap).not.toContain('/blog/tags/');
	});
});

test('home hero links to the résumé and a contact address (en + az)', async ({ page }) => {
	for (const lang of ['en', 'az']) {
		await page.goto(`/${lang}/`);
		const hire = page.locator('.hire');
		await expect(hire.locator('a[href="/resume/"]')).toBeVisible();
		await expect(hire.locator('a[href^="mailto:"]')).toBeVisible();
	}
});

test('phone header on the home page keeps social links and the EN | AZ switch', async ({ page }) => {
	await page.setViewportSize({ width: 375, height: 800 });
	await page.goto('/en/');
	const header = page.locator('header');
	await expect(header.getByRole('link', { name: 'LinkedIn' })).toBeVisible();
	await expect(header.getByRole('link', { name: 'GitHub' })).toBeVisible();
	await expect(header.locator('.lang-toggle')).toBeVisible();
	// Nothing in the header may push the page wider than the phone screen.
	const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
	expect(overflow).toBeLessThanOrEqual(0);
});

test('résumé LinkedIn and GitHub are clickable links', async ({ page }) => {
	await page.goto('/resume/');
	const contact = page.locator('.contact');
	await expect(contact.locator('a[href="https://www.linkedin.com/in/rufat-malikov-295aab22"]')).toBeVisible();
	await expect(contact.locator('a[href="https://github.com/TesterBaku"]')).toBeVisible();
});

test('AZ sidebar group labels are in Azerbaijani', async ({ page }) => {
	await page.goto('/az/projects/');
	const labels = (await page.locator('#starlight__sidebar .group-label').allTextContents()).map((l) => l.trim());
	expect(labels).toContain('Layihələr');
	expect(labels).toContain('SDET-lər üçün Python');
	expect(labels).not.toContain('Projects');
	expect(labels).not.toContain('Python for SDETs');
});
