'use client';

import { useEffect, useState } from 'react';

export function StatusPanel({ readyLabel }: { readyLabel: string }) {
  const [status, setStatus] = useState<'loading' | 'ready'>('loading');

  useEffect(() => {
    const timer = setTimeout(() => setStatus('loading'), 250);
    return () => clearTimeout(timer);
  }, []);

  return <p role="status" data-state={status}>{status === 'loading' ? 'Carregando…' : readyLabel}</p>;
}
