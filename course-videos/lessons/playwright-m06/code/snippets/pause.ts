test('bu addımı debug et', async ({ page }) => {
  await page.goto('/checkout');
  await page.fill('#email', 'user@example.com');
  await page.pause(); // icra burada dayanır; Inspector açılır
  await page.click('#submit');
});
