const BasePage = require('./BasePage');
const { expect } = require('@playwright/test');

class ProfilePage extends BasePage {
  constructor(page) {
    super(page);
    this.nameInput  = page.locator('#profile_name');
    this.emailInput = page.locator('#profile_email');
    this.saveButton = page.locator('button:has-text("Update Profile")');
  }

  async goto() {
    await this.navigate('/auth/profile');
  }

  async updateName(newName) {
    await this.nameInput.clear();
    await this.nameInput.fill(newName);
    await this.saveButton.click();
  }

  async assertNameUpdated(expectedName) {
    await this.waitForFlashMessage('success');
    await expect(this.nameInput).toHaveValue(expectedName);
  }
}

module.exports = ProfilePage;
