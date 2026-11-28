// 1. Məhsul kartını tap (konteyner)
const card = page.locator('.product-card').first();
// 2. Həmin kartın içindəki düyməni tap (uşaq)
await card.getByRole('button', { name: 'Add to Cart' }).click();

// Admin məhsullar cədvəli: bütün sıralar
const rows = page.locator('table tbody tr.table-row');
const secondRow = rows.nth(1);                       // ikinci sıra (0-dan)
const productName = secondRow.locator('td').nth(1);  // ikinci xana
await rows.last().locator('a:has-text("Edit")').click();
