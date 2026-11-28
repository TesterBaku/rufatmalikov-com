import { test, expect } from '@playwright/test';

const button = '<button id="order" disabled onclick="this.textContent=\'OK\'">'
  + 'Sifariş ver</button>';

test('click düymə aktiv olana qədər gözləyir', async ({ page }) => {
  await page.goto('/products');
  await page.evaluate((html) => {
    document.body.insertAdjacentHTML('afterbegin', html);
    // düymə yalnız 1.5 saniyə sonra aktiv olur
    setTimeout(() => (document.getElementById('order').disabled = false), 1500);
  }, button);
  await page.locator('#order').click(); // yuxu yoxdur
  await expect(page.locator('#order')).toHaveText('OK');
});

test('heç vaxt aktiv olmayan düymə', async ({ page }) => {
  await page.goto('/products');
  await page.evaluate((html) =>
    document.body.insertAdjacentHTML('afterbegin', html), button);
  await page.locator('#order').click({ timeout: 2_000 });
});
