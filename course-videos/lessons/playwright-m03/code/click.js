// Sadə click: Playwright özü gözləyir
await page.getByRole('button', { name: 'Log In' }).click();

// Double-click: sətirdə redaktə
await page.locator('.editable-cell').dblclick();

// Sağ click: kontekst menyusu
await page.locator('.product-card').click({ button: 'right' });

// Force click: actionability yoxlamalarını atlayır, ehtiyatla!
await page.locator('#hidden-trigger').click({ force: true });
