import { createRoot } from 'react-dom/client';
import { items } from './catalog-filter';
import { label } from './label';
import { notice } from './notice';

createRoot(document.getElementById('root')!).render(
  <main>
    <h1>Catálogo</h1>
    <p>{label}</p>
    <p>{notice}</p>
    <ul>{items.map((item) => <li key={item.id}>{item.name}</li>)}</ul>
  </main>,
);
