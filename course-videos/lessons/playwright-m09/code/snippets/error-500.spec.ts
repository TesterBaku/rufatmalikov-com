test('server 500 qaytardıqda xəta səhifəsi göstərir', async ({ page }) => {
  await page.route('**/products', route =>
    route.fulfill({
      status: 500,
      contentType: 'text/html',
      body: '<h1>Internal Server Error</h1>',
    })
  );
  const response = await page.goto('/products');
  expect(response!.status()).toBe(500);
  await expect(page.getByText('Internal Server Error')).toBeVisible();
});
