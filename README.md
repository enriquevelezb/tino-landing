# Tino

**Your goals, always moving.** / **Tus metas, siempre en marcha.**

Tino is a persistent personal agent. It remembers your goals, watches your sources around the clock, and leaves you a few cards each morning. You approve with one tap, and what you approve gets done.

This repository holds the public landing page of Tino, in English (`site/`) and Spanish (`site/es/`).

## What the page shows

- A persistent agent that works without being asked, and a team of specialists that grows with your goals.
- Integrations with the apps you already use, through the open MCP standard.
- Skills in an open format.
- Per-tool permissions: automatic, asks me, not allowed.
- Autonomy earned through results, never assumed.
- Memory you can see, correct and take with you, independent of the AI model underneath.

## Structure

| Path | Purpose |
|---|---|
| `site/index.html` | English page (default) |
| `site/es/index.html` | Spanish page |
| `site/estilo.css` | Shared styles, light and dark |
| `scripts/landing-fuente.html` | Single source of every text, both languages |
| `scripts/landing-idiomas.py` | Builds both pages from the single source |

Edit text only in `scripts/landing-fuente.html`, then run `python3 scripts/landing-idiomas.py`. Both languages always share the same structure.

## Run it locally

```
cd site && python3 -m http.server 8765
```

Open http://localhost:8765/ (English) or http://localhost:8765/es/ (Spanish).

## Design notes

- One typeface (Inter), neutral paper and ink, and a single accent gradient reserved for the Tino sphere and the main button.
- Light and dark themes follow the system setting. Motion respects the reduced-motion setting.
- Every interactive element is at least 44 px and works with a keyboard and a screen reader.

## License

All rights reserved. © Tino. Contact: privacidad@tinoagents.com
