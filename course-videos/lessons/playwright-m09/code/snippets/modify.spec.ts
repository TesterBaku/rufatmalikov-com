test('hər məhsula YENİ nişanı əlavə edir', async ({ page }) => {
  await page.route('**/products', async route => {
    // Real sorğunun keçməsinə icazə verin
    const response = await route.fetch();
    const html = await response.text();

    // Cavabı dəyişdirin
    const dəyişdirilmiş = html.replaceAll('<h3>', '<h3>YENİ · ');

    await route.fulfill({ response, body: dəyişdirilmiş });
  });

  await page.goto('/products');
  const kartlar = page.getByTestId('product-card');
  await expect(kartlar.first()).toContainText('YENİ · ');
  await expect(page.getByText('YENİ · ')).toHaveCount(await kartlar.count());
});
