import type { Exports } from '../data/useExports';
import { GlossaryTerm } from '../components/GlossaryTerm';
import { feeModelLabel, pairExplanation } from '../copy/labels';

export function DataTrust({ data }: { data: Exports }) {
  return <div className="guide-content">
    <section className="band band--white">
      <div className="band-heading"><p className="eyebrow">The Wanderer · behind the scenes</p><h2>How we got <em>here.</em></h2>
        <p className="lead">A short account of the method, the data, and the limits worth keeping in view.</p></div>
      <div className="method-grid">
        <article className="paper-card"><span className="card-number">01</span><h3>The sample</h3>
          <p>Daily MCX gold futures observations from {data.meta.development_period.start} to {data.meta.development_period.end}.</p></article>
        <article className="paper-card"><span className="card-number">02</span><h3>The comparison</h3>
          <p>Related contracts are compared within the same expiry month. {pairExplanation('GOLDPETAL/GOLDTEN')} {pairExplanation('GOLDGUINEA/GOLDTEN')}</p></article>
        <article className="paper-card"><span className="card-number">03</span><h3>The costs</h3>
          <p>Results include brokerage assumptions and selected slippage. The headline uses {feeModelLabel('zerodha_style')}.</p></article>
      </div>
      <div className="glossary-row" aria-label="Quick glossary">
        <GlossaryTerm term="MCX"/><GlossaryTerm term="futures contract"/><GlossaryTerm term="expiry"/><GlossaryTerm term="lot"/>
        <GlossaryTerm term="purity (995/999)"/><GlossaryTerm term="gap (R)"/><GlossaryTerm term="z-score"/><GlossaryTerm term="flag"/>
        <GlossaryTerm term="delivery window"/><GlossaryTerm term="slippage"/><GlossaryTerm term="brokerage"/><GlossaryTerm term="basis points"/>
      </div>
    </section>
    <section className="band band--yellow"><div className="takeaway takeaway--light">
      <div><span className="eyebrow">Confidence and limits</span><h2>Descriptive,<br />not a <em>forecast.</em></h2></div>
      <p>There are about three months of daily observations from one market period. The sample is small. It can help frame questions, but historical results do not predict future performance. This is not investment advice.</p>
    </div></section>
    <section className="band band--charcoal lab-notes-band">
      <details className="lab-notes"><summary>Lab notes <span>Optional technical detail</span></summary>
        <div className="lab-note-grid">
          <section><h3>Checks recorded in the export</h3><ul>{data.meta.step_statuses.map(row => <li key={row.step}><b>{row.step}: {row.status}</b> — {row.reason}</li>)}</ul></section>
          <section><h3>Costs and later dates</h3><p>Cost details were checked on {data.meta.costs_retrieved}. Source: {data.meta.costs_sources.join('; ')}.</p>
            <p>{data.meta.sealed_data_policy}</p><p>The headline fee model is {feeModelLabel('zerodha_style')}.</p></section>
          <section><h3>Final check</h3><p>A final check on {data.finalTest.sealed_sessions} later trading days produced no tradable signals, so it neither confirms nor contradicts the result.</p>
            <p>Recorded outcome: {data.finalTest.status}; {data.finalTest.trades} trades, {data.finalTest.flagged_episodes} flagged episodes, reconciliation {data.finalTest.reconciliation}.</p>
            <p>Process note: {data.finalTest.process_note}</p></section>
          <section><h3>Second idea</h3><p>Gate: {data.findings.variant_2_gate}. Search status: {data.findings.search_status}.</p></section>
        </div>
      </details>
    </section>
  </div>;
}
