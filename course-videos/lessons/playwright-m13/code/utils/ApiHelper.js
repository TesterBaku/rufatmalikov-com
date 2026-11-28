class ApiHelper {
  constructor(request, baseURL = 'http://localhost:3000') {
    this.request = request;
    this.baseURL = baseURL;
  }

  async getProducts() {
    const response = await this.request.get(`${this.baseURL}/api/products`);
    return response.json();
  }

  async createOrder(customerEmail, items) {
    const response = await this.request.post(`${this.baseURL}/api/orders`, {
      data: { email: customerEmail, items },
    });
    return { status: response.status(), body: await response.json() };
  }
}

module.exports = ApiHelper;
