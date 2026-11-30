import { expect, test } from '@playwright/test';

test('filtro aprovado, estados, estilos e interação por teclado', async ({ page }) => {
  await page.goto('/');
  const filter = page.getByRole('checkbox', { name: 'Somente disponíveis' });
  const control = page.locator('.catalog-filter');
  await expect(control).toHaveCSS('background-color', 'rgb(232, 241, 250)');
  await expect(control).toHaveCSS('color', 'rgb(23, 49, 74)');
  await expect(control).toHaveCSS('border-radius', '8px');
  await expect(control).toHaveCSS('padding', '12px');
  await expect(page.getByRole('listitem')).toHaveText(['Caderno', 'Lápis']);
  await expect(filter).not.toBeChecked();
  await page.keyboard.press('Tab');
  await expect(filter).toBeFocused();
  await page.keyboard.press('Space');
  await expect(filter).toBeChecked();
  await expect(page.getByRole('listitem')).toHaveText(['Caderno']);
  await page.keyboard.press('Space');
  await expect(page.getByRole('listitem')).toHaveText(['Caderno', 'Lápis']);
});
