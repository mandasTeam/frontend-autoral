import { expect, test } from '@playwright/test';

test('preserva o layout e anuncia a transição de carregamento', async ({ page }) => {
  const response = await page.goto('/', { waitUntil: 'commit' });
  expect(await response.text()).toContain('data-state="loading"');
  await expect(page.getByRole('heading', { name: 'Disponibilidade' })).toBeVisible();
  const status = page.getByRole('status');
  await expect(status).toHaveText('Serviço disponível', { timeout: 4000 });
  await expect(status).toHaveAttribute('data-state', 'ready');
});
