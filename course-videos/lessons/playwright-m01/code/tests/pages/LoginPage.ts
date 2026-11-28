import { Page, Locator } from '@playwright/test';

export class LoginPage {
  page: Page;
  emailInput: Locator;
  loginButton: Locator;

  constructor(page: Page) {
    this.page = page;
    this.emailInput = page.getByLabel('Email');
    // XƏTA: loginButton heç vaxt mənimsədilmir
  }

  async login(email: string, password: string) {
    await this.emailInput.fill(email);
    await this.page.getByLabel('Password').fill(password);
    await this.loginButton.click();
  }
}
