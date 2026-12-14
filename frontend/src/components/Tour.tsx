import { useState } from 'react';

const steps = [
  { title: 'Meet the guides', text: 'Each cat points to one part of the research story. Choose any guide from the stack.' },
  { title: 'Follow the numbers', text: 'The charts show exported historical values. Controls select a reported result; they do not estimate new ones.' },
  { title: 'Keep the limits close', text: 'This is a small historical sample from one market period. It is not a forecast or investment advice.' },
];

export function Tour({ onClose }: { onClose: () => void }) {
  const [step, setStep] = useState(0);
  return <div className="tour-backdrop" role="presentation" onMouseDown={event => { if (event.target === event.currentTarget) onClose(); }}>
    <section className="tour-card" role="dialog" aria-modal="true" aria-labelledby="tour-title">
      <span className="eyebrow">A short first visit · {step + 1} of {steps.length}</span>
      <h2 id="tour-title">{steps[step]!.title}</h2><p>{steps[step]!.text}</p>
      <div className="tour-actions"><button type="button" className="quiet-button" onClick={onClose}>Skip tour</button>
        <button type="button" className="primary-button" onClick={() => step + 1 === steps.length ? onClose() : setStep(step + 1)}>{step + 1 === steps.length ? 'Start exploring' : 'Next'}</button></div>
    </section>
  </div>;
}
