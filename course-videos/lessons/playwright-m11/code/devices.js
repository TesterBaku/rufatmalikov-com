// devices.js — devices xəritəsindən bir neçə profil
const { devices } = require('@playwright/test');

for (const name of ['Desktop Chrome', 'iPhone 13', 'Pixel 5', 'iPad Pro 11']) {
  const d = devices[name];
  console.log(name.padEnd(15), d.viewport, 'DPR', d.deviceScaleFactor,
    'mobil', d.isMobile, 'toxunma', d.hasTouch, d.defaultBrowserType);
}
console.log('Cəmi:', Object.keys(devices).length, 'profil');
