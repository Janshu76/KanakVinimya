import type { CSSProperties } from 'react';
import type { Exports } from '../data/useExports';
import { cats } from '../data/cats';
import { guides } from '../data/guides';
import { CatArt } from '../components/CatArt';

export function Home({ data, onBoop }: { data: Exports; onBoop: () => void }) {
  const contracts = Object.keys(data.contracts.contracts).length;
  const sessions = new Set(data.observations.series.flatMap(series => series.observations.map(row => row.date))).size;
  const flaggedDays = new Set(data.autopsy.episodes.map(row => row.start_date)).size;
  return <main className="home-page">
    <section className="home-hero" data-tour="home">
      <div className="home-copy">
        <p className="eyebrow">A pocket-sized field guide · September–November 2026</p>
        <h1>Do small price gaps turn into <em>profit?</em></h1>
        <p className="home-subtitle">A friendly look at two related MCX gold futures contracts, and what costs do to the result.</p>
        <a className="primary-button" href="#/guide/lookout">Start with the Lookout <span aria-hidden="true">↗</span></a>
        <aside className="reminder-card"><span>Good to know</span><p>Costs matter. The sample is small, and this guide is descriptive, not a prediction.</p></aside>
        <div className="home-stats" aria-label="Research sample counts">
          <Stat value={contracts} label="contracts studied"/><Stat value={sessions} label="trading sessions"/><Stat value={flaggedDays} label="flagged days"/>
        </div>
      </div>
      <div className="stack-area" data-tour="guides">
        <p className="stack-instruction">Choose a guide<br/>to begin <span aria-hidden="true">↓</span></p>
        <div className="cat-stack">{guides.map((guide, index) => <a key={guide.slug} className="stack-cat" style={{ '--i': index } as CSSProperties}
          href={`#/guide/${guide.slug}`} aria-label={`${guide.title} ${guide.accent}: ${guide.section}`}>
          <CatArt cat={cats[guide.catIndex]!}/><span className="stack-label"><b>0{index + 1}</b> {guide.title} <em>{guide.accent}</em><small>{guide.section}</small></span>
        </a>)}</div>
        <button className="boop-trigger" onClick={onBoop} type="button" aria-label="Boop the Sentinel">
          <CatArt cat={cats[6]!}/><span>BOOP ME</span>
        </button>
      </div>
    </section>
    <section className="home-intro" data-tour="research"><span className="eyebrow">Seven guides · one research story</span>
      <h2>Take the path<br/>that feels <em>right.</em></h2>
      <p>Start with the headline, inspect the gap, or go straight to the cost lab. The Wanderer explains the method and its limits.</p>
      <div className="home-links">{guides.map((guide, index) => <a key={guide.slug} href={`#/guide/${guide.slug}`}><span>0{index + 1}</span><b>{guide.title} <em>{guide.accent}</em></b><small>{guide.section}</small><i aria-hidden="true">↗</i></a>)}</div>
    </section>
  </main>;
}

function Stat({ value, label }: { value: number; label: string }) {
  return <div className="home-stat"><b>{value}</b><span>{label}</span></div>;
}
