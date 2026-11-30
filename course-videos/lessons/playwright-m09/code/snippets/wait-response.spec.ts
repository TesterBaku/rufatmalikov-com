test('products səhifəsini gözləyib yoxlayır', async ({ page }) => {
  // Sorğunu tətikləyən əməliyyatdan ƏVVƏL dinləməyə başlayın
  const cavabVədi = page.waitForResponse('**/products');

  await page.goto('/products');
  const response = await cavabVədi;
  expect(response.status()).toBe(200);
});

// Predikat ilə: URL və status birlikdə
const response = await page.waitForResponse(
  res => res.url().endsWith('/products') && res.status() === 200
);
