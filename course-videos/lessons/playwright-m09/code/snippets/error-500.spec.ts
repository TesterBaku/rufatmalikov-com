test('API 500 qaytardıqda xəta mesajı göstərir', async ({ page }) => {
  await page.route('**/api/products', route =>
    route.fulfill({
      status: 500,
      contentType: 'application/json',
      body: JSON.stringify({ error: 'Daxili Server Xətası' }),
    })
  );

  await page.goto('/products');
  await expect(page.getByText('Bir şey səhv getdi')).toBeVisible();
});
