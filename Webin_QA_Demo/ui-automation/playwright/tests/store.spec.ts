import { test, expect } from '@playwright/test';
test('store displays seeded products', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByRole('heading', { name: 'Webin Demo Store' })).toBeVisible();
  await expect(page.getByText('Demo Wireless Headphones')).toBeVisible();
  await expect(page.getByText('Demo Mechanical Keyboard')).toBeVisible();
});
test('add-to-cart action provides confirmation', async ({ page }) => {
  await page.goto('/');
  await page.locator('[data-testid="product-101"] button').click();
  await expect(page.locator('#message')).toContainText('Added 101');
});
test('small mobile viewport has no document-level horizontal overflow', async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 800 });
  await page.goto('/');
  const dimensions = await page.evaluate(() => ({ width: document.documentElement.clientWidth, scroll: document.documentElement.scrollWidth }));
  expect(dimensions.scroll).toBeLessThanOrEqual(dimensions.width);
});

test('product names are rendered as text, not executable markup', async ({ page, request }) => {
  const marker = 'webin-xss-marker';
  const created = await request.post('/api/products', { data: { name: '<img src=x onerror="window[\\''+marker+'\\']=1">', price: 1, stock: 0 } });
  expect(created.status()).toBe(201);
  await page.goto('/');
  await expect(page.locator('#products img')).toHaveCount(0);
  await expect(page.locator('#products')).toContainText('<img src=x onerror="window[\\''+marker+'\\']=1">');
  expect(await page.evaluate((key) => (window as any)[key], marker)).toBeUndefined();
});

test('malformed JSON returns a controlled 400 response', async ({ request }) => {
  const response = await request.post('/api/products', {
    data: '{"name":',
    headers: { 'content-type': 'application/json' }
  });
  expect(response.status()).toBe(400);
  expect(await response.json()).toEqual({ error: 'Malformed JSON request body' });
});

test('cart buttons have product-specific accessible names', async ({ page }) => {
  await page.goto('/');
  await expect(page.getByRole('button', { name: 'Add Demo Wireless Headphones to cart' })).toBeVisible();
});
