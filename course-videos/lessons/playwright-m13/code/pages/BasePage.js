class BasePage {
  constructor(page) {
    this.page = page;
  }

  async navigate(path) {
    await this.page.goto(path);
  }

  async waitForFlashMessage(type = 'success') {
    return this.page.locator(`.flash-${type}`).waitFor();
  }
}

module.exports = BasePage;
