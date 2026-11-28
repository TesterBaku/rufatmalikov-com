// pages/LoginPage.ts — BUNU ETMƏYİN
async login(email: string, password: string) {
  await this.emailInput.fill(email);
  await this.passwordInput.fill(password);
  await this.loginButton.click();
  // YANLIŞ: bu assertion page object-də deyil, testdə olmalıdır
  await expect(this.page.locator('.flash-success')).toBeVisible();
}
