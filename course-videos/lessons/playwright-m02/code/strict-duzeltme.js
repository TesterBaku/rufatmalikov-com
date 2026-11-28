// 1 — rol + adla daha spesifik ol
await page.getByRole('button', { name: 'Log In' }).click();

// 2 — konteynerə zəncirlə
await page.locator('.cart-table .table-row')
  .filter({ hasText: 'Wireless Mouse' })
  .getByRole('button', { name: 'Remove' })
  .click();

// 3 — sıra sabitdirsə .first(), .last() və ya .nth()
await page.locator('.notification button.close').first().click();
