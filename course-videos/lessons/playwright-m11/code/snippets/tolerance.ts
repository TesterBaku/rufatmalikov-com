// playwright.config.ts — bütün paket üçün
export default defineConfig({
  expect: {
    toHaveScreenshot: { maxDiffPixels: 100 },
  },
});
// Təkid daxilində: say və ya piksel payı (0–1)
await expect(page).toHaveScreenshot('a.png', { maxDiffPixels: 50 });
await expect(page).toHaveScreenshot('b.png', { maxDiffPixelRatio: 0.02 });
// Tam səhifə: bütün sürüşdürülə bilən sənəd
await expect(page).toHaveScreenshot('c.png', { fullPage: true });
