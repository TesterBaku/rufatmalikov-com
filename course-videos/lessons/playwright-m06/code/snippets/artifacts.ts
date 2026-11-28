// playwright.config.ts
use: {
  trace: 'on-first-retry',        // yalnız yenidən cəhddə trace qeyd et
  // trace: 'retain-on-failure',  // yalnız uğursuz testin trace-ini saxla
  screenshot: 'only-on-failure',  // test uğursuz olduqda PNG çək
  video: 'retain-on-failure',     // yalnız uğursuz testin videosunu saxla
}
