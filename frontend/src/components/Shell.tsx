import type { ReactNode } from 'react';
import { cats } from '../data/cats';
import { guides } from '../data/guides';
import { CatArt } from './CatArt';

export function Shell({ children, motion, setMotion, sound, setSound, replayTour }: {
  children: ReactNode; motion: boolean; setMotion: (value: boolean) => void;
  sound: boolean; setSound: (value: boolean) => void; replayTour: () => void;
}) {
  return <div className="site-shell">
    <header className="topbar">
      <a className="wordmark" href="#/" aria-label="KanakVinimya home">KV<span aria-hidden="true">✳</span></a>
      <p className="topbar-note">A small field guide to gold futures</p>
      <nav className="top-links" aria-label="Main navigation"><a href="#/">Home</a><a href="#/guide/lookout">Start with the Lookout</a><a href="#/guide/wanderer">Method and limits</a></nav>
      <div className="top-controls">
        <button className="motion-toggle" onClick={() => setMotion(!motion)} aria-pressed={!motion} type="button">{motion ? 'Motion on' : 'Motion off'}</button>
        <button className="motion-toggle" onClick={() => setSound(!sound)} aria-pressed={sound} type="button">Sound {sound ? 'on' : 'off'}</button>
      </div>
    </header>
    {children}
    <footer className="footer"><span>KanakVinimya · descriptive research</span><span>Historical data is not a prediction.</span><button onClick={replayTour} type="button">Replay the tour ↗</button></footer>
    <nav className="bottom-nav" aria-label="Guide navigation">
      <a className="home-nav" href="#/" aria-label="Home"><span aria-hidden="true">⌂</span><small>Home</small></a>
      {guides.map(guide => <a href={`#/guide/${guide.slug}`} key={guide.slug} aria-label={guide.title + ' ' + guide.accent}>
        <CatArt cat={cats[guide.catIndex]!} className="nav-cat"/><small>{guide.slug === 'sun-chaser' ? 'Sun-Chaser' : guide.slug === 'night-archivist' ? 'Archivist' : guide.slug[0]!.toUpperCase() + guide.slug.slice(1)}</small>
      </a>)}
    </nav>
  </div>;
}
