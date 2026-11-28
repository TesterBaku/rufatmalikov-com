test('mock API-dən məhsul siyahısını göstərir', async ({ page }) => {
  await page.route('**/api/products', route =>
    route.fulfill({
      status: 200,
      contentType: 'application/json',
      body: JSON.stringify([{ id: 1, name: 'Mock Məhsul', price: 9.99 }]),
    })
  );

  await page.goto('/products');
  await expect(page.getByText('Mock Məhsul')).toBeVisible();
});
