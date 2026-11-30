import assert from 'node:assert/strict';
import { label } from '../src/label.ts';
import { notice } from '../src/notice.ts';

const expectations = {
  label: [label, 'Catálogo de papelaria'],
  notice: [notice, 'Seleção de demonstração'],
};
const [actual, expected] = expectations[process.argv[2]];
assert.equal(actual, expected);
console.log(`Texto verificado: ${actual}`);
