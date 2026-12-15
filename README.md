# LeoTime social

Visuels Instagram de @leotime.fr, servis à Metricool via `raw.githubusercontent.com`.

- `posts/AAAA-MM/` : visuels PNG 1080×1350 + JSON source de chaque lot
- `tools/render.py` : génération (Playwright, Fraunces + Nunito)
- `tools/assets/` : lion fleuri (`leo-logo.svg`) et icônes lion de leotime.fr

```bash
python3 tools/render.py tools/assets posts/2026-12 posts/2026-12/posts-2026-12-16.json
```
