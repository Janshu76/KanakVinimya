import { useEffect, useRef, useState, type CSSProperties } from 'react';
import type { Cat } from '../data/cats';

export function Scene({ cat, compact = false }: { cat: Cat; compact?: boolean }) {
  const [pointer, setPointer] = useState({ x: 0, y: 0 });
  const sceneRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    let frame = 0;
    const update = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const scene = sceneRef.current;
        if (!scene) return;
        const distance = scene.getBoundingClientRect().top;
        scene.style.setProperty('--scroll-shift', `${Math.max(-28, Math.min(28, distance * -0.035))}px`);
      });
    };
    window.addEventListener('scroll', update, { passive: true });
    update();
    return () => { window.removeEventListener('scroll', update); cancelAnimationFrame(frame); };
  }, []);
  return <div ref={sceneRef} className={`scene scene--${cat.scene} ${compact ? 'scene--compact' : ''}`} onPointerMove={e => {
    const r = e.currentTarget.getBoundingClientRect();
    setPointer({ x: (e.clientX-r.left)/r.width-.5, y: (e.clientY-r.top)/r.height-.5 });
  }} style={{ '--px': `${pointer.x * 18}px`, '--py': `${pointer.y * 10}px` } as CSSProperties} aria-label={`Illustrated ${cat.habitat} landscape`}>
    <div className="scene-stars"/><div className="scene-layer scene-layer--far"><span className="hill hill-a"/><span className="hill hill-b"/><span className="sun-disc"/></div>
    <div className="scene-layer scene-layer--mid"><span className="house house-a"/><span className="house house-b"/><span className="windmill"><i/><i/><i/><i/></span><span className="cloud cloud-a"/><span className="cloud cloud-b"/></div>
    <div className="scene-layer scene-layer--near"><span className="grass grass-a"/><span className="grass grass-b"/><span className="flower flower-a">✿</span><span className="flower flower-b">✿</span><span className="trail-line"/></div>
    {!compact && <div className="scene-caption"><span>FIELD NOTE 0{cat.slug === 'the-lookout' ? '1' : '7'}</span><strong>{cat.habitat}</strong><em>scroll to wander ↓</em></div>}
  </div>;
}
