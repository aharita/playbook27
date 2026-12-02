# Playbook27 — The 2027 Technical Generalist (90-Day Study eBook)

A sequential, one-day-per-page self-contained study eBook for Engineering Managers who remain strong Software Engineers—built around **80% deep reading + 20% inline coding (~1 hour/day)** with custom inline SVG visuals, build-time syntax highlighting, and local progress tracking.

**Live site:** https://aharita.github.io/playbook27/  
**Full 90-Day Syllabus:** [ROADMAP.md](./ROADMAP.md)

## Local Development (Live Hot Reload)

```bash
npm install
npm run build   # compiles dist/ (index.html + day-XX.html + minified styles.css)
npm run dev     # serves http://127.0.0.1:8765/ with live hot reload
```

## Architecture
- `parts/day-XX.html` — Individual daily chapters (zero collapsible panels, custom SVGs, inline code blocks)
- `shell.html` & `src/styles.css` — Multi-page book-reader layout + self-contained Tailwind v4 & syntax theme
- `build.js` — Compiles static pages, runs build-time `highlight.js`, validates structure, and writes `dist/.nojekyll`
- `.github/workflows/deploy.yml` — Automatically builds and publishes `dist/` to GitHub Pages on every push to `main`
