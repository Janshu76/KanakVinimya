import { useEffect, useState } from 'react';
import { useExports } from './data/useExports';
import { guideBySlug } from './data/guides';
import { Shell } from './components/Shell';
import { Tour } from './components/Tour';
import { Home } from './pages/Home';
import { GuidePage } from './pages/GuidePage';

function currentSlug(): string | undefined {
  return window.location.hash.match(/^#\/guide\/([^?]+)/)?.[1];
}

function firstVisitTour(): boolean {
  try { return window.localStorage.getItem('kv-guide-tour-seen') !== 'yes'; }
  catch { return false; }
}

export default function App() {
  const exportsState = useExports();
  const [slug, setSlug] = useState(currentSlug);
  const [motion, setMotion] = useState(() => !window.matchMedia?.('(prefers-reduced-motion: reduce)').matches);
  const [sound, setSound] = useState(false);
  const [tourOpen, setTourOpen] = useState(firstVisitTour);
  const [boopOpen, setBoopOpen] = useState(false);
  const [boopNote, setBoopNote] = useState('');

  useEffect(() => {
    const onRoute = () => {
      setSlug(currentSlug());
      window.scrollTo({ top: 0, behavior: motion ? 'smooth' : 'auto' });
    };
    window.addEventListener('hashchange', onRoute);
    if (!window.location.hash) window.location.hash = '#/';
    return () => window.removeEventListener('hashchange', onRoute);
  }, [motion]);

  useEffect(() => { document.documentElement.dataset.motion = motion ? 'on' : 'off'; }, [motion]);

  const closeTour = () => {
    try { window.localStorage.setItem('kv-guide-tour-seen', 'yes'); } catch { /* storage is optional */ }
    setTourOpen(false);
  };
  const playBoop = () => {
    if (!sound) return;
    try {
      const AudioContextClass = window.AudioContext;
      if (!AudioContextClass) return;
      const context = new AudioContextClass();
      const oscillator = context.createOscillator(); const gain = context.createGain();
      oscillator.type = 'sine'; oscillator.frequency.value = 520;
      gain.gain.setValueAtTime(0.07, context.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, context.currentTime + 0.12);
      oscillator.connect(gain); gain.connect(context.destination); oscillator.start(); oscillator.stop(context.currentTime + 0.12);
      oscillator.onended = () => void context.close();
    } catch { /* sound is an optional extra */ }
  };
  const boop = () => { setBoopOpen(true); playBoop(); };
  const nudgeSentinel = () => {
    if (exportsState.loading || 'error' in exportsState) return;
    const grid = [...new Set(exportsState.data.backtest.summaries.map(row => row.slippage_bps))].sort((a, b) => a - b);
    const params = new URLSearchParams(window.location.hash.split('?').slice(1).join('?'));
    const current = Number(params.get('slip') ?? 0);
    const index = Math.max(0, grid.indexOf(current));
    const next = grid[Math.min(index + 1, grid.length - 1)] ?? 0;
    params.set('slip', String(next));
    window.location.hash = `/guide/sentinel?${params.toString()}`;
    setBoopNote(`The Sentinel moved slippage to ${next} basis points so you can compare the next exported result.`);
    playBoop();
  };

  return <Shell motion={motion} setMotion={setMotion} sound={sound} setSound={setSound} replayTour={() => setTourOpen(true)}>
    {exportsState.loading ? <main className="state-page" role="status"><p className="eyebrow">Getting the field guide ready</p><h1>Gathering the exported notes…</h1></main>
      : 'error' in exportsState ? <main className="state-page" role="alert"><p className="eyebrow">A little pause</p><h1>The research notes did not load.</h1><p>Refresh the page to try again. The guide reads only its same-site public data.</p></main>
        : slug && guideBySlug.has(slug) ? <GuidePage guide={guideBySlug.get(slug)!} data={exportsState.data} onSentinelBoop={nudgeSentinel}/>
          : <Home data={exportsState.data} onBoop={boop}/>}
    {boopNote && <p className="boop-explanation" role="status">{boopNote}</p>}
    {tourOpen && <Tour onClose={closeTour}/>}
    {boopOpen && <div className="tour-backdrop" role="presentation" onMouseDown={event => { if (event.target === event.currentTarget) setBoopOpen(false); }}>
      <section className="tour-card boop-modal" role="dialog" aria-modal="true" aria-labelledby="boop-title">
        <span className="eyebrow">Sentinel says hello</span><h2 id="boop-title">A tiny boop.</h2>
        <p>Costs can change what remains after a gap, so compare the same exported setup as you adjust assumptions.</p>
        <button className="primary-button" type="button" onClick={() => setBoopOpen(false)}>Back to the guides</button>
      </section>
    </div>}
  </Shell>;
}
