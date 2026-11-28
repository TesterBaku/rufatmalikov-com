// hasText — mətnə görə daralt
const totalProductsCard = page.locator('.card')
  .filter({ hasText: 'Total Products' });

// has — uşaq elementə görə daralt
const pendingRows = page.locator('tr.table-row')
  .filter({ has: page.locator('.badge-warning') });

// Zərif — sıralama dəyişsə sınır
await rows.nth(0).locator('button:has-text("Edit")').click();
// Davamlı — sıra nə olursa olsun düzgün sıranı tapır
await rows.filter({ hasText: 'Wireless Mouse' })
  .locator('button:has-text("Edit")')
  .click();
