import assert from 'node:assert/strict';
import test from 'node:test';
import { filterItems, items } from '../src/catalog-filter.ts';

test('filtra disponibilidade preservando ordem e entrada', () => {
  assert.deepEqual(filterItems(items, 'all'), items);
  assert.deepEqual(filterItems(items, 'available').map(({ id }) => id), ['r1']);
  assert.deepEqual(filterItems([], 'available'), []);
  assert.deepEqual(items.map(({ id }) => id), ['r1', 'r2']);
});
