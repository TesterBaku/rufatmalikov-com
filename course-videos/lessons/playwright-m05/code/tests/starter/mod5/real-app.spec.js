import { test, expect } from '@playwright/test';

test.describe('Real tətbiqi gözləmək', () => {

  test('veb-first assertion yavaş səhifəni gözləyir', async ({ page }) => {
    // ?delay=2000 serverin cavabı 2s saxlamasına səbəb olur
    await page.goto('/products?delay=2000');

    // waitForTimeout yoxdur: assertion sadəcə kartlar render olana qədər gözləyir
    await expect(page.locator('.product-card')).not.toHaveCount(0);
  });

  test('cavabı Promise.all ilə tut', async ({ page }) => {
    // Dinləyici onu tetikleyen naviqasiyadan ƏVVƏL qeydiyyata alınır
    const [response] = await Promise.all([
      page.waitForResponse(
        (resp) =>
          resp.url().includes('/products') && resp.request().method() === 'GET'
      ),
      page.goto('/products?search=Wireless'),
    ]);

    expect(response.ok()).toBeTruthy();
    await expect(page.locator('.product-card')).not.toHaveCount(0);
  });
});
