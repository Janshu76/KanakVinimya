import { useState, type ReactNode } from 'react';
import { glossary, type GlossaryKey } from '../copy/glossary';

export function GlossaryTerm({ term, children }: { term: GlossaryKey; children?: ReactNode }) {
  const [open, setOpen] = useState(false);
  return <span className="glossary-term">
    <button type="button" aria-expanded={open} onClick={() => setOpen(value => !value)}>
      {children ?? term}
    </button>
    {open && <span className="glossary-popover" role="tooltip">{glossary[term]}</span>}
  </span>;
}
