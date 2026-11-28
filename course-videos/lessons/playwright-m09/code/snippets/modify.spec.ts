test('API cavabına əlavə sahə qoyur', async ({ page }) => {
  await page.route('**/api/products', async route => {
    // Real sorğunun keçməsinə icazə verin
    const response = await route.fetch();
    const body = await response.json();

    // Cavabı dəyişdirin
    const dəyişdirilmiş = body.map((p: any) => ({ ...p, nişan: 'YENİ' }));

    await route.fulfill({
      response,
      body: JSON.stringify(dəyişdirilmiş),
    });
  });

  await page.goto('/products');
});
