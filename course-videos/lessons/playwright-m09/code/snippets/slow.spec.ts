test('yavaş cavab ən azı 2 saniyə çəkir', async ({ page }) => {
  await page.route('**/products', async route => {
    // Sorğunu 2 saniyə gecikdir
    await new Promise(resolve => setTimeout(resolve, 2000));
    await route.continue();
  });

  const start = Date.now();
  await page.goto('/products');
  expect(Date.now() - start).toBeGreaterThanOrEqual(2000);
  await expect(page.getByTestId('product-card').first()).toBeVisible();
});
