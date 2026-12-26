# theme-builder

A free, public **color themes + app icon themes skill** and CSS token system designed to fix the generic AI "classic Facebook-style" web color theme (sterile `#FFFFFF` cards on `#F0F2F5` gray with `#1877F2` blue buttons and purple-indigo gradients).

Anyone can download, copy, remix, and use it commercially or personally under **CC BY 4.0** — no login, no build step, and no external dependencies required.

Every color theme ships with synchronized **light and dark modes**, native browser UI theming (`color-scheme`, `light-dark()`, `accent-color`, `scrollbar-color`, `::selection`, `:focus-visible`, `@media (forced-colors: active)`), and **176/176 WCAG 2.1 AA contrast checks passing** (≥ 4.5:1 normal text, ≥ 3.0:1 UI borders).

## Download & Use

### Option 1: One-Click Download (No Git Needed)

Grab the latest packaged release from **[GitHub Releases (v1.1.0)](https://github.com/akadityapathak/theme-builder/releases/latest)**:

- **[`theme-builder v1.1.0 (ZIP)`](https://github.com/akadityapathak/theme-builder/archive/refs/tags/v1.1.0.zip)** — Complete color-theme + icon-theme skills, CSS themes, JSON tokens, contrast checker, interactive previews, README, and CC BY 4.0 license.
- **[`theme-builder v1.1.0 (TAR.GZ)`](https://github.com/akadityapathak/theme-builder/archive/refs/tags/v1.1.0.tar.gz)** — Same full bundle as a compressed tarball.
- **[`all-themes.css` (Raw)](https://raw.githubusercontent.com/akadityapathak/theme-builder/v1.1.0/themes/all-themes.css)** — Single drop-in stylesheet containing all 8 color themes.
- **[`icon-themes.css` (Raw)](https://raw.githubusercontent.com/akadityapathak/theme-builder/v1.1.0/themes/icon-themes.css)** — Pure CSS surface/glass/glow/hardware recipes for all 8 icon themes.

Or download the live `main` branch directly: **[Download ZIP](https://github.com/akadityapathak/theme-builder/archive/refs/heads/main.zip)**.

### Option 2: Direct CDN Links (Instant Use in HTML)

```html
<!doctype html>
<html lang="en" data-theme="citrus-conservatory">
  <head>
    <meta name="color-scheme" content="light dark">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/akadityapathak/theme-builder@v1.1.0/themes/all-themes.css">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/akadityapathak/theme-builder@v1.1.0/themes/icon-themes.css">
  </head>
</html>
```

### Option 3: Git Clone & AI Agent Skill Install

```bash
# Project-local skill folder (.agents/skills/theme-builder)
mkdir -p .agents/skills
git clone --depth 1 https://github.com/akadityapathak/theme-builder.git .agents/skills/theme-builder
```

Or download individual files with `curl`:

```bash
curl -fsSLO https://raw.githubusercontent.com/akadityapathak/theme-builder/v1.1.0/themes/all-themes.css
curl -fsSLO https://raw.githubusercontent.com/akadityapathak/theme-builder/v1.1.0/themes/icon-themes.css
```

## Curated Color Themes

Omit `data-mode` on `<html>` to follow the user's OS light/dark preference automatically, or set `data-mode="light"` / `data-mode="dark"` to lock a mode.

| ID | Name | Core Swatches | Best For | Paired Icon Theme | Direct CSS |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `sunset` | **Sunset** | `#EA6113` `#F88F22` `#FBB931` `#FFE3B3` | Warm, energetic creator tools | `frosted-glass` | [sunset.css](./themes/sunset.css) |
| `cherry-editorial` | **Cherry Editorial** | `#990012` `#FDF8F5` | Newsrooms, fashion, minimalist | `ink-silhouette` | [cherry-editorial.css](./themes/cherry-editorial.css) |
| `volt-charcoal` | **Volt Charcoal** | `#101920` `#FFE715` | Industrial dashboards, dev tools | `matte-tactile` | [volt-charcoal.css](./themes/volt-charcoal.css) |
| `citrus-conservatory` | **Citrus Conservatory** | `#FE7A25` `#E9E8CA` `#006732` | Retro botanical, indie SaaS | `bold-squircle-kit` | [citrus-conservatory.css](./themes/citrus-conservatory.css) |
| `nocturne-cyan` | **Nocturne Cyan** | `#04141E` `#64DBE8` `#FF6D04` | Technical & AI apps (no purple slop) | `obsidian-glow` | [nocturne-cyan.css](./themes/nocturne-cyan.css) |
| `wine-heavenly` | **Wine & Heavenly** | `#930400` `#FFF7E6` `#95BAEB` | Editorial serif, cultural brands | `ink-silhouette` | [wine-heavenly.css](./themes/wine-heavenly.css) |
| `imperial-gold` | **Imperial Gold** | `#FFDD00` `#3D0B37` | Luxury showcases, gaming, launches | `orbital-matte` | [imperial-gold.css](./themes/imperial-gold.css) |
| `bordo-salon` | **Bordo Salon** | `#6C151E` `#0F3D3A` `#F5DABF` | Boutique finance, architecture | `matte-tactile` | [bordo-salon.css](./themes/bordo-salon.css) |

> **Pixel-verified hex codes:** The `cherry-editorial` (`#990012` / `#FDF8F5`) and `volt-charcoal` (`#101920` / `#FFE715`) palettes were pixel-sampled from the actual reference swatches to correct mislabeled hex strings printed on the original inspiration graphics.

## App Icon Themes (`skills/icon-theme/`)

After selecting a color theme, apply **one** cohesive icon **style grammar** from [`skills/icon-theme/SKILL.md`](./skills/icon-theme/SKILL.md) and [`references/icon-themes.json`](./references/icon-themes.json).

> **Style only — zero copyrighted icons:** This repo intentionally contains **no third-party app icons or reference images**. It only provides reusable visual style rules (containers, glass blur, recessed bays, lighting, rims, stroke widths, and `--tb-*` color mappings).

| Icon Theme ID | Name | Visual Grammar | Best For |
| :--- | :--- | :--- | :--- |
| `frosted-glass` | **Frosted Glass Duotone** | Overlapping solid back plate + translucent blur front pane | UI feature icons & cards |
| `ink-silhouette` | **High-Contrast Ink Mark** | Elevated squircle + bold negative-space silhouette | Minimalist app marks & favicons |
| `obsidian-glow` | **Obsidian Edge-Glow** | Glossy dark squircle + bottom aurora glow + glass rim | Dark-first AI, media & audio apps |
| `matte-tactile` | **Matte Recessed Hardware** | Anodized matte squircle + sunken pill bezel tray | CLI, dev tools & hardware UIs |
| `inflated-3d` | **Playful Inflated 3D** | Pillowed saturated clay/vinyl surface & soft depth | Consumer apps & hero tiles |
| `bold-squircle-kit` | **Expressive Squircle Badges** | Strict unified squircle grid + 1 focal silhouette | App suites, docks & launchers |
| `orbital-matte` | **Orbital Satin Sphere** | Open-canvas matte sphere + glossy swooping ribbon | Hero brand marks & splash screens |
| `neon-outline` | **Neon Tube Outline** | Dark canvas monoline rounded strokes + tight outer bloom | Dark nav rails, gaming & music UIs |

## Previews & Contrast Validator

- **Color themes preview:** Open [`preview/index.html`](./preview/index.html) to switch between all 8 color themes, compare vs **Before: Classic Facebook Blue**, toggle Light/Dark mode, and copy hex codes or CSS.
- **Icon themes preview:** Open [`preview/icon-themes.html`](./preview/icon-themes.html) to preview all 8 icon style grammars with original geometric primitives tinted live by your selected color theme.
- **WCAG 2.1 AA validator (Python 3 stdlib, zero deps):**

```bash
python3 scripts/check_contrast.py references/palettes.json
```

## Repository Structure

```text
theme-builder/
├── LICENSE                       # Creative Commons Attribution 4.0 International (CC BY 4.0)
├── README.md
├── SKILL.md                      # Main skill: color theme → icon theme workflow
├── skills/
│   └── icon-theme/
│       └── SKILL.md              # Standalone app icon theme skill (style grammar only)
├── references/
│   ├── palettes.json             # 8 palettes with verified light/dark semantic tokens
│   ├── anti-patterns.md          # Checklist for eliminating default Facebook-blue AI styling
│   └── icon-themes.json          # 8 icon theme specs + color-theme pairing matrix
├── themes/
│   ├── all-themes.css            # All 8 color themes keyed by :root[data-theme="..."]
│   ├── icon-themes.css           # Pure CSS surface recipes for all 8 icon themes
│   └── <theme-id>.css            # 8 standalone single-theme CSS files
├── scripts/
│   └── check_contrast.py         # WCAG 2.1 AA contrast checker CLI
└── preview/
    ├── index.html                # Interactive color themes & Before/After preview
    └── icon-themes.html          # Interactive icon themes preview (original primitives)
```

## License & Attribution

This work is licensed under a **[Creative Commons Attribution 4.0 International License (CC BY 4.0)](./LICENSE)**.

You are free to share, download, adapt, and use it for any purpose (including commercially) with attribution:

```text
Color palettes, icon theme grammars, and CSS tokens from theme-builder by akadityapathak (https://github.com/akadityapathak/theme-builder), licensed under CC BY 4.0.
```
