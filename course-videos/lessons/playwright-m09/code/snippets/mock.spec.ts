test('mock məhsul siyahısını göstərir', async ({ page }) => {
  await page.route('**/products', route =>
    route.fulfill({
      contentType: 'text/html; charset=utf-8',
      body: `<h1>All Products</h1>
             <div data-testid="product-card"><h3>Mock Məhsul</h3></div>`,
    })
  );
  await page.goto('/products');
  await expect(page.getByText('Mock Məhsul')).toBeVisible();
  await expect(page.getByTestId('product-card')).toHaveCount(1);
  await expect(page.getByText('Mechanical Keyboard')).toHaveCount(0);
});
