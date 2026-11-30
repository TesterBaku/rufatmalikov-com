test('səhifə analytics olmadan yüklənir', async ({ page }) => {
  // Analytics və izləmə skriptlərini blokla
  await page.route('**/*analytics*', route => route.abort());
  await page.route('**/*tracking*', route => route.abort());
  await page.goto('/');
  await expect(page.getByRole('heading', { name: 'Welcome' })).toBeVisible();
});

test('səhifə şəkilsiz yüklənir (daha sürətli)', async ({ page }) => {
  await page.route('**/*.{png,jpg,jpeg,gif,webp,svg}', route => route.abort());
  await page.goto('/products');
  await expect(page.getByText('Mechanical Keyboard')).toBeVisible();
});
