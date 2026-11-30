test.beforeEach(async ({ page }) => {
  // Hər test öz təzə istifadəçisi və öz boş səbəti ilə
  const id = `${Date.now()}${Math.random().toString(36).slice(2, 6)}`;
  const email = `shopper-${id}@test.io`;
  await page.goto('/auth/register');
  await page.locator('#name').fill('Test Shopper');
  await page.locator('#email').fill(email);
  await page.locator('#password').fill('secret123');
  await page.getByTestId('register-submit').click();
  await page.goto('/products');
  await page.locator('[data-testid="add-to-cart"]').first().click();
  await page.goto('/checkout');
});
