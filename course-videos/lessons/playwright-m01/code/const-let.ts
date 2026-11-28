const baseURL = 'http://localhost:3000';  // yenidən mənimsədilməyəcək
let retryCount = 0;                        // sonra dəyəri dəyişəcək
retryCount = retryCount + 1;               // OK: let yenidən mənimsətməyə icazə verir

const config = { retries: 1 };
config.retries = 2;       // OK: buna icazə verilir
config = { retries: 3 };  // XƏTA: referansı yenidən mənimsədə bilməzsiniz

if (true) {
  let message = 'Salam!';
}
console.log(message);  // XƏTA: ReferenceError: message is not defined
