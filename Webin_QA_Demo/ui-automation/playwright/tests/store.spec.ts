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
