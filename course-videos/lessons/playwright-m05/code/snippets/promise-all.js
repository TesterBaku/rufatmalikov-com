// YANLIŞ — cavab dinləyicidən əvvəl gələ bilər
await page.click('.daha-yüklə');
const response = await page.waitForResponse('**/api/products');

// DÜZGÜN — dinləyici click-dən əvvəl qeydiyyata alınır
const [response] = await Promise.all([
  page.waitForResponse('**/api/products'),
  page.click('.daha-yüklə'),
]);
expect(response.ok()).toBeTruthy();
