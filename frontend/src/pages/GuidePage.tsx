import { useEffect, useState } from 'react';
import type { Exports } from '../data/useExports';
import { cats } from '../data/cats';
import { guides } from '../data/guides';
import type { Guide } from '../data/guides';
import { CatArt } from '../components/CatArt';
import { ParallaxScene } from '../components/ParallaxScene';
import { Overview } from './Overview';
import { EdgeLab } from './EdgeLab';
import { DataTrust } from './DataTrust';
import { feeModelLabel, horizonLabel, pairLabel, sizeLabel, viewLabel } from '../copy/labels';
import { numberIN } from '../lib/format';

export function GuidePage({ guide, data, onSentinelBoop }: { guide: Guide; data: Exports; onSentinelBoop: () => void }) {
  const [distance, setDistance] = useState(0);
  const index = guides.indexOf(guide);
  const previous = guides[(index + guides.length - 1) % guides.length]!;
  const next = guides[(index + 1) % guides.length]!;
  const cat = cats[guide.catIndex]!;
  const query = new URLSearchParams(window.location.hash.split('?').slice(1).join('?'));
  const primary = data.findings.headline_template[0];
  const pair = query.get('pair') ?? primary?.pair ?? 'GOLDPETAL/GOLDTEN';
  const view = query.get('view') ?? primary?.config.view ?? 'COMBINED (HEADLINE)';
  const horizon = Number(query.get('h') ?? primary?.config.horizon ?? 3);
  const size = Number(query.get('size') ?? primary?.config.size ?? 1);
  const model = query.get('model') ?? primary?.config.model ?? 'zerodha_style';
  const slip = Number(query.get('slip') ?? primary?.config.slippage_bps ?? 0);

  useEffect(() => {
    const update = () => {
      const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      setDistance(Math.min(100, Math.round((window.scrollY / max) * 100)));
    };
    window.addEventListener('scroll', update, { passive: true }); update();
    return () => window.removeEventListener('scroll', update);
  }, [guide.slug]);

  const tryExample = () => {
    const params = new URLSearchParams(window.location.hash.split('?').slice(1).join('?'));
    params.set('pair', 'GOLDPETAL/GOLDTEN'); params.set('view', 'COMBINED (HEADLINE)');
    params.set('h', '3'); params.set('size', '1'); params.set('model', 'zerodha_style'); params.set('slip', '0');
    window.location.hash = `/guide/${guide.slug}?${params.toString()}`;
  };

  return <main className="guide-page" key={guide.slug}>
    <section className={`guide-hero guide-hero--${guide.slug}`} data-tour="hero">
      <div className="guide-hero-copy"><span className="eyebrow">Guide {index + 1} of {guides.length} · {guide.section}</span>
        <h1>{guide.title}<br/><em>{guide.accent}</em></h1>
        <p className="guide-intro">{guide.intro}</p>
        <div className="speech-bubble">“{guide.speech}”</div>
        <div className="hero-actions"><button type="button" className="primary-button" onClick={tryExample}>Try an example ↗</button>
          {guide.slug === 'sentinel' && <button type="button" className="boop-inline" onClick={onSentinelBoop}>Boop the Sentinel</button>}</div>
      </div>
      <div className="guide-hero-art"><div className="sun-ring" aria-hidden="true"/><CatArt cat={cat}/></div>
      <aside className="field-hud" aria-label="Current guide details"><span>FIELD NOTES</span>
        <b>{numberIN.format(data.observations.series.flatMap(series => series.observations).length ? new Set(data.observations.series.flatMap(series => series.observations.map(row => row.date))).size : 0)} sessions · Sep–Nov 2026</b>
        <small>Pair · {pairLabel(pair)}</small><small>View · {viewLabel(view)}</small>
        <small>{horizonLabel(horizon)} · {sizeLabel(size)}</small><small>{feeModelLabel(model)} · {numberIN.format(slip)} bps slippage</small>
        <i aria-label="Decorative cat mood">{guide.mood} · decorative</i>
        <small>Distance walked · {distance}%</small></aside>
      <a className="scroll-cue" href="#what-you-see">Scroll to explore ↓</a>
    </section>
    <ParallaxScene kind={guide.slug} caption={guide.scene}/>
    <section className="band band--white" id="what-you-see" data-tour="research">
      <div className="band-heading"><span className="eyebrow">What you’re looking at</span><h2>{guide.section}</h2></div>
      <ul className="reading-list">{guide.reading.map(line => <li key={line}>{line}</li>)}</ul>
      {guide.placeholder ? <div className="placeholder-card"><CatArt cat={cat} className="sleeping-cat"/><div><span className="eyebrow">Still in the field</span><h3>This guide is still being trained.</h3><p>There are no results here yet. This page will fill in when its exported data is ready.</p></div></div>
        : <GuideContent guide={guide} data={data}/>}
    </section>
    <section className="band band--yellow"><div className="band-heading"><span className="eyebrow">How to read it</span><h2>Keep these in <em>mind.</em></h2></div>
      <ul className="tips-list">{guide.tips.map((tip, i) => <li key={tip}><span>0{i + 1}</span>{tip}</li>)}</ul>
    </section>
    <section className="band band--charcoal"><div className="takeaway"><div><span className="eyebrow">What it means</span><h2>One clear<br/><em>takeaway.</em></h2></div><p>{guide.takeaway}</p></div>
      <nav className="guide-pagination" aria-label="Previous and next guide">
        <a href={`#/guide/${previous.slug}`}>← Previous <b>{previous.title} <em>{previous.accent}</em></b></a>
        <a className="stack-link" href="#/">Back to the stack · Guide {index + 1} of {guides.length}</a>
        <a href={`#/guide/${next.slug}`}>Next → <b>{next.title} <em>{next.accent}</em></b></a>
      </nav>
    </section>
  </main>;
}

function GuideContent({ guide, data }: { guide: Guide; data: Exports }) {
  if (guide.slug === 'lookout') return <Overview data={data}/>;
  if (guide.slug === 'sentinel') return <EdgeLab data={data}/>;
  if (guide.slug === 'wanderer') return <DataTrust data={data}/>;
  return null;
}
