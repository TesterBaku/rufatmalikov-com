// Status kodu yoxlaması
expect(res.status()).toBe(201);

// ok() — istənilən 2xx üçün true-dur
expect(res.ok()).toBeTruthy();

// JSON gövdə yoxlamaları
const body = await res.json();
expect(body).toHaveProperty('id');
expect(body.email).toBe('istifadeci@nümunə.com');
expect(body).not.toHaveProperty('password'); // təhlükəsizlik yoxlaması!
