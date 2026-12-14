import { useEffect, useRef } from 'react';

export function ParallaxScene({ kind, caption }: { kind: string; caption: string }) {
  const scene = useRef<HTMLElement>(null);
  useEffect(() => {
    let frame = 0;
    const update = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        if (!scene.current || document.documentElement.dataset.motion === 'off') return;
        const offset = scene.current.getBoundingClientRect().top;
        scene.current.style.setProperty('--scene-y', `${Math.max(-26, Math.min(26, offset * -0.035))}px`);
      });
    };
    window.addEventListener('scroll', update, { passive: true }); update();
    return () => { window.removeEventListener('scroll', update); cancelAnimationFrame(frame); };
  }, []);
  return <section ref={scene} className={`parallax-scene parallax-scene--${kind}`} aria-label={caption}>
    <div className="parallax-layer parallax-layer--far" aria-hidden="true"><span className="scene-sun"/><span className="scene-cloud scene-cloud--a"/><span className="scene-cloud scene-cloud--b"/></div>
    <div className="parallax-layer parallax-layer--mid" aria-hidden="true"><span className="scene-hill scene-hill--a"/><span className="scene-hill scene-hill--b"/></div>
    <div className="parallax-layer parallax-layer--near" aria-hidden="true"><span className="scene-grass"/><span className="scene-trail"/></div>
    <p className="scene-caption">{caption}</p>
  </section>;
}
