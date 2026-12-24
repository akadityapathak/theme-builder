# theme-builder

A drop-in **color themes skill** and CSS token system designed to fix the generic AI "classic Facebook-style" web color theme (sterile `#FFFFFF` cards on `#F0F2F5` gray with `#1877F2` blue buttons and purple-indigo gradients).

Every theme ships with synchronized **light and dark modes**, native browser UI theming (`color-scheme`, `light-dark()`, `accent-color`, `scrollbar-color`, `::selection`, `@media (forced-colors: active)`), and **176/176 WCAG 2.1 AA contrast checks passing** (≥ 4.5:1 normal text, ≥ 3.0:1 UI borders).

## Curated Themes

| ID | Name | Core Swatches | Mood / Best For | Default Mode |
| :--- | :--- | :--- | :--- | :--- |
| `sunset` | **Sunset** | `#EA6113` `#F88F22` `#FBB931` `#FFE3B3` | Warm, energetic, amber-glow editorial & creator tools | Dark |
| `cherry-editorial` | **Cherry Editorial** | `#990012` `#FDF8F5` | Newsrooms, fashion, bold minimalist publications | Light |
| `volt-charcoal` | **Volt Charcoal** | `#101920` `#FFE715` | Industrial dashboards, sports, high-contrast dev tools | Dark |
| `citrus-conservatory` | **Citrus Conservatory** | `#FE7A25` `#E9E8CA` `#006732` | Retro botanical, warm studio, hospitality, indie SaaS | Light |
| `nocturne-cyan` | **Nocturne Cyan** | `#04141E` `#64DBE8` `#FF6D04` | Technical apps & AI tools without purple slop | Dark |
| `wine-heavenly` | **Wine & Heavenly** | `#930400` `#FFF7E6` `#95BAEB` | Editorial serif sites, heritage brands, cultural apps | Light |
| `imperial-gold` | **Imperial Gold** | `#FFDD00` `#3D0B37` | Luxury showcases, automotive, gaming, expressive launches | Dark |
| `bordo-salon` | **Bordo Salon** | `#6C151E` `#0F3D3A` `#F5DABF` | Boutique finance, architecture, luxury editorial products | Light |

> **Pixel-verified hex codes:** The `cherry-editorial` (`#990012` / `#FDF8F5`) and `volt-charcoal` (`#101920` / `#FFE715`) palettes were pixel-sampled from the actual reference swatches to correct mislabeled hex strings printed on the original inspiration graphics.

## Quick Start

### 1. Use as a CSS theme in any web app

```html
<!doctype html>
<html lang="en" data-theme="citrus-conservatory">
  <head>
    <meta name="color-scheme" content="light dark">
    <link rel="stylesheet" href="themes/all-themes.css">
  </head>
</html>
```

- Omit `data-mode` to follow the user's OS light/dark preference automatically.
- Set `data-mode="light"` or `data-mode="dark"` on `<html>` to lock a mode.
- Or drop in a single standalone file such as `themes/nocturne-cyan.css`.

### 2. Use as an AI Agent Skill

Copy [`SKILL.md`](./SKILL.md), [`references/`](./references/), [`themes/`](./themes/), and [`scripts/`](./scripts/) into your agent's skills directory (for example, `.agents/skills/theme-builder/`). The agent will automatically select a cohesive palette, replace generic blue/gray defaults, and validate contrast.

### 3. Preview Interactively

Open [`preview/index.html`](./preview/index.html) in a browser to switch between all 8 themes, compare side-by-side against **Before: Classic Facebook Blue**, toggle Light/Dark mode, inspect live WCAG contrast ratios, and copy swatch hex codes or CSS custom properties.

### 4. Validate Contrast Ratios

```bash
python3 scripts/check_contrast.py references/palettes.json
```

Zero external dependencies required (Python 3 standard library only).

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

## License

This work is licensed under a [Creative Commons Attribution 4.0 International License (CC BY 4.0)](./LICENSE).

You are free to:
- **Share** — copy and redistribute the material in any medium or format.
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially.

Under the following terms:
- **Attribution** — give appropriate credit to `akadityapathak/theme-builder`, provide a link to the license, and indicate if changes were made.
