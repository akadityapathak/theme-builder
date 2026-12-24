# theme-builder

A free, public **color themes skill** and CSS token system designed to fix the generic AI "classic Facebook-style" web color theme (sterile `#FFFFFF` cards on `#F0F2F5` gray with `#1877F2` blue buttons and purple-indigo gradients).

Anyone can download, copy, remix, and use it commercially or personally under **CC BY 4.0** — no login, no build step, and no external dependencies required.

Every theme ships with synchronized **light and dark modes**, native browser UI theming (`color-scheme`, `light-dark()`, `accent-color`, `scrollbar-color`, `::selection`, `:focus-visible`, `@media (forced-colors: active)`), and **176/176 WCAG 2.1 AA contrast checks passing** (≥ 4.5:1 normal text, ≥ 3.0:1 UI borders).

## Download & Use

### Option 1: One-Click Download (No Git Needed)

Grab the latest packaged release from **[GitHub Releases (v1.0.0)](https://github.com/akadityapathak/theme-builder/releases/latest)**:

- **[`theme-builder-v1.0.0.zip`](https://github.com/akadityapathak/theme-builder/releases/download/v1.0.0/theme-builder-v1.0.0.zip)** — Complete skill, CSS themes, JSON tokens, contrast checker, interactive preview, README, and CC BY 4.0 license.
- **[`theme-builder-css-v1.0.0.zip`](https://github.com/akadityapathak/theme-builder/releases/download/v1.0.0/theme-builder-css-v1.0.0.zip)** — Lightweight bundle with just the CSS theme files, `palettes.json`, and `LICENSE`.
- **[`all-themes.css`](https://github.com/akadityapathak/theme-builder/releases/download/v1.0.0/all-themes.css)** — Single drop-in stylesheet containing all 8 themes.

Or download the live `main` branch directly: **[Download ZIP](https://github.com/akadityapathak/theme-builder/archive/refs/heads/main.zip)**.

### Option 2: Direct CDN Link (Instant Use in HTML)

Drop this straight into your `<head>` — no files to download:

```html
<!doctype html>
<html lang="en" data-theme="citrus-conservatory">
  <head>
    <meta name="color-scheme" content="light dark">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/akadityapathak/theme-builder@v1.0.0/themes/all-themes.css">
  </head>
</html>
```

Want just one theme? Swap `all-themes.css` for any individual theme URL below (e.g., `themes/sunset.css`).

### Option 3: Git Clone

```bash
git clone https://github.com/akadityapathak/theme-builder.git
```

### Option 4: Download via `curl`

```bash
# Single stylesheet with all 8 themes
curl -fsSLO https://raw.githubusercontent.com/akadityapathak/theme-builder/v1.0.0/themes/all-themes.css

# Or download a single theme (example: nocturne-cyan)
curl -fsSLO https://raw.githubusercontent.com/akadityapathak/theme-builder/v1.0.0/themes/nocturne-cyan.css
```

### Option 5: Install as an AI Agent Skill

Unzip `theme-builder-v1.0.0.zip` (or clone the repo) into your agent's skills folder:

```bash
# Project-local skill folder (.agents/skills/theme-builder)
mkdir -p .agents/skills
git clone --depth 1 https://github.com/akadityapathak/theme-builder.git .agents/skills/theme-builder
```

Includes `SKILL.md`, `references/`, `themes/`, and `scripts/` so any skill-compatible coding agent (Antigravity, Claude Code, Codex, Cursor, etc.) can automatically pick a cohesive palette, replace generic blue/gray defaults, and verify contrast.

## Curated Themes

Omit `data-mode` on `<html>` to follow the user's OS light/dark preference automatically, or set `data-mode="light"` / `data-mode="dark"` to lock a mode.

| ID | Name | Core Swatches | Best For | Default Mode | Direct CSS |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `sunset` | **Sunset** | `#EA6113` `#F88F22` `#FBB931` `#FFE3B3` | Warm, energetic creator tools | Dark | [sunset.css](./themes/sunset.css) |
| `cherry-editorial` | **Cherry Editorial** | `#990012` `#FDF8F5` | Newsrooms, fashion, minimalist | Light | [cherry-editorial.css](./themes/cherry-editorial.css) |
| `volt-charcoal` | **Volt Charcoal** | `#101920` `#FFE715` | Industrial dashboards, dev tools | Dark | [volt-charcoal.css](./themes/volt-charcoal.css) |
| `citrus-conservatory` | **Citrus Conservatory** | `#FE7A25` `#E9E8CA` `#006732` | Retro botanical, indie SaaS | Light | [citrus-conservatory.css](./themes/citrus-conservatory.css) |
| `nocturne-cyan` | **Nocturne Cyan** | `#04141E` `#64DBE8` `#FF6D04` | Technical & AI apps (no purple slop) | Dark | [nocturne-cyan.css](./themes/nocturne-cyan.css) |
| `wine-heavenly` | **Wine & Heavenly** | `#930400` `#FFF7E6` `#95BAEB` | Editorial serif, cultural brands | Light | [wine-heavenly.css](./themes/wine-heavenly.css) |
| `imperial-gold` | **Imperial Gold** | `#FFDD00` `#3D0B37` | Luxury showcases, gaming, launches | Dark | [imperial-gold.css](./themes/imperial-gold.css) |
| `bordo-salon` | **Bordo Salon** | `#6C151E` `#0F3D3A` `#F5DABF` | Boutique finance, architecture | Light | [bordo-salon.css](./themes/bordo-salon.css) |

> **Pixel-verified hex codes:** The `cherry-editorial` (`#990012` / `#FDF8F5`) and `volt-charcoal` (`#101920` / `#FFE715`) palettes were pixel-sampled from the actual reference swatches to correct mislabeled hex strings printed on the original inspiration graphics.

## Preview & Contrast Validator

- **Interactive preview:** Open [`preview/index.html`](./preview/index.html) in any browser to switch between all 8 themes, compare side-by-side against **Before: Classic Facebook Blue**, toggle Light/Dark mode, inspect live WCAG contrast ratios, and copy hex codes or CSS snippets.
- **CLI validator (Python 3 stdlib, zero deps):**

```bash
python3 scripts/check_contrast.py references/palettes.json
```

## Repository Structure

```text
theme-builder/
├── LICENSE                       # Creative Commons Attribution 4.0 International (CC BY 4.0)
├── README.md
├── SKILL.md                      # AI agent skill instructions
├── references/
│   ├── palettes.json             # All 8 palettes with verified light/dark semantic tokens
│   └── anti-patterns.md          # Checklist for eliminating default Facebook-blue AI styling
├── themes/
│   ├── all-themes.css            # All 8 themes keyed by :root[data-theme="..."]
│   └── <theme-id>.css            # 8 standalone single-theme CSS files
├── scripts/
│   └── check_contrast.py         # WCAG 2.1 AA contrast checker CLI
└── preview/
    └── index.html                # Interactive theme switcher & Before/After preview
```

## License & Attribution

This work is licensed under a **[Creative Commons Attribution 4.0 International License (CC BY 4.0)](./LICENSE)**.

You are free to:
- **Share** — copy, download, and redistribute the material in any medium or format.
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially.

As long as you give appropriate credit (feel free to copy this line):

```text
Color palettes and theme tokens from theme-builder by akadityapathak (https://github.com/akadityapathak/theme-builder), licensed under CC BY 4.0.
```
