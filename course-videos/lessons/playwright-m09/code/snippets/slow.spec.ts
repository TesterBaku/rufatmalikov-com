test('yavaş API zamanı yükləmə vəziyyətini göstərir', async ({ page }) => {
  await page.route('**/api/products', async route => {
    // Cavabı 2 saniyə gecikdir
    await new Promise(resolve => setTimeout(resolve, 2000));
    await route.continue();
  });

  await page.goto('/products');
  // Yükləmə fırlanıcısının göründüyünü yoxlayın
  await expect(page.getByTestId('yuklenme-firlanici')).toBeVisible();
});
