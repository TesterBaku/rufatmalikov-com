// Yalnız formanı skan et
const results = await new AxeBuilder({ page })
  .include('form')
  .analyze();

// Üçüncü tərəf widget-i xaric et
await new AxeBuilder({ page }).exclude('#third-party-chat-widget').analyze();

// Müəyyən bir qaydanı söndür (səbəbini sənədləşdir!)
await new AxeBuilder({ page }).disableRules(['color-contrast']).analyze();
