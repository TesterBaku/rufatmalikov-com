// playwright.config.ts — bütün paket üçün
export default defineConfig({
  expect: {
    toHaveScreenshot: { maxDiffPixels: 100 },
  },
});

// Təkid daxilində
await expect(page).toHaveScreenshot('homepage.png', { maxDiffPixels: 50 });

// Tam səhifə: bütün sürüşdürülə bilən sənəd
await expect(page).toHaveScreenshot('checkout.png', { fullPage: true });
