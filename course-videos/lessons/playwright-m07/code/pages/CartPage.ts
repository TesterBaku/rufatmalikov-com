import { Page, Locator } from '@playwright/test';
import { BasePage } from './BasePage';

export class CartPage extends BasePage {
  readonly cartItems: Locator;
  readonly removeButtons: Locator;
  readonly checkoutButton: Locator;
  readonly emptyCartMessage: Locator;

  constructor(page: Page) {
    super(page);
    this.cartItems = page.locator('.cart-table .table-row');
    this.removeButtons = page.locator('.btn-danger');
    this.checkoutButton = page.locator('a[href="/checkout"]');
    this.emptyCartMessage = page.getByText('Your cart is empty');
  }

  async goto() {
    await this.navigate('/cart');
  }

  async getItemCount(): Promise<number> {
    return this.cartItems.count();
  }

  async removeFirstItem() {
    await this.removeButtons.first().click();
  }

  async proceedToCheckout() {
    await this.checkoutButton.click();
  }
}
