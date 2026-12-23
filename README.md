# MESMERIZE ✳ VOL. II

**Five new studies in motion** — imaginary businesses, real craft. A creative frontend exercise: no frameworks, no build step, every page a single self-contained HTML file. Sequel to [Vol. I](https://github.com/architgore050/mesmerize-lab).

**→ Live gallery: https://architgore050.github.io/mesmerize-lab-2/**

| # | Study | Imaginary business | Technique | Signature moment |
|---|-------|--------------------|-----------|------------------|
| 00 | [Gallery](https://architgore050.github.io/mesmerize-lab-2/index.html) | The collection itself | Canvas 2D | Five live mini-renders, one per study, plus a ribbon hero |
| 01 | [CHROMAFLOW](https://architgore050.github.io/mesmerize-lab-2/01-chromaflow.html) | A generative colour instrument | Canvas 2D · simplex curl noise | 12,000 ink strands, ten live dials, pointer stirring, PNG export |
| 02 | [PERIHELION](https://architgore050.github.io/mesmerize-lab-2/02-perihelion.html) | Black-hole orbital voyages | Three.js · GLSL · UnrealBloom | Shader accretion disk with doppler beaming, orbit camera, booking flow, space drone |
| 03 | [KINETIQ](https://architgore050.github.io/mesmerize-lab-2/03-kinetiq.html) | Motion identity studio | CSS motion · IO · Web Audio | Five verbs cycle and repaint the page accent; velocity-skewed tickers; magnetic cursor |
| 04 | [EMBER & OAK](https://architgore050.github.io/mesmerize-lab-2/04-ember-oak.html) | Small-batch coffee roasters | Inline SVG art · cart state | Hand-built SVG packaging, animated roast curve, full cart with undo + checkout |
| 05 | [BOREALIS](https://architgore050.github.io/mesmerize-lab-2/05-borealis.html) | Glass-igloo aurora lodge | Raw WebGL fragment shader | One triangle renders the whole sky: fbm curtains, stars, snow, moon; forecast + booking + wind ambience |

## Principles

- **One hero moment per page**, a few supporting motions, a quiet micro-layer.
- **Steerable, not static** — studies 01, 02 and 05 carry a permanently visible control rail; every dial applies live.
- **Honest performance** — capped pixel ratios, batched draw calls, one rAF loop per page, static geometry reused.
- **Sound is opt-out, never noise** — synthesized ambience tied to visible events, one mute control at the top.
- **prefers-reduced-motion** gets a calm, fully usable version of every page.
- **Graceful fallbacks** — no WebGL? PERIHELION keeps its reservation desk, BOREALIS paints a CSS sky.

## Run locally

```bash
git clone https://github.com/architgore050/mesmerize-lab-2.git
cd mesmerize-lab-2
python -m http.server 8000
# open http://localhost:8000
```

Fonts load from the jsDelivr Fontsource CDN; Three.js (study 02) from the jsDelivr npm CDN. Everything else is inline.

## Structure

```
index.html            gallery with live previews
01-chromaflow.html    generative colour instrument
02-perihelion.html    cinematic black-hole observatory
03-kinetiq.html       kinetic type studio
04-ember-oak.html     roastery commerce
05-borealis.html      shader aurora lodge
tools/delcheck.py     tiny delimiter-balance JS checker used during the build
```

Built for the joy of it · December 2026.
