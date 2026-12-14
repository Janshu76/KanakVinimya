# Curious by Nature — companion stories

A static React + TypeScript experience for seven illustrated cat companions. It uses hash routes (`#/` and `#/cats/:slug`), inline SVG artwork, and CSS/DOM motion so it runs without remote assets, a backend, or a motion library. CSS transforms and `IntersectionObserver` keep the parallax and reveal effects small; CSS and runtime settings honor reduced motion.

## Run locally

```sh
npm install
npm run dev
```

For a production build, run `npm run typecheck`, `npm run lint`, `npm run test`, then `npm run build`. Set `VITE_BASE` at build time when deploying beneath a path, for example `VITE_BASE=/cats/`.

All character copy, field notes, coordinates, and scenery details are fictional story content. All illustrations are generated from local SVG markup. No research exports are loaded by this site.
