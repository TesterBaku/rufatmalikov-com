await expect(page).toHaveScreenshot('checkout.png', {
  mask: [
    page.locator('.timestamp'),
    page.locator('.user-avatar'),
    page.locator('[data-testid="recommended-products"]'),
  ],
});
