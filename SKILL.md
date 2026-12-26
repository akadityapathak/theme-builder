---
name: theme-builder
description: Replace generic AI "classic Facebook-style" white-and-blue (#1877F2) or indigo-purple gradient web themes with curated, WCAG AA-verified color palettes. Use whenever designing, styling, building, or restyling a website, landing page, dashboard, or web app UI and you want distinctive, cohesive, high-contrast light and dark color themes.
---

# Theme Builder — Anti-Facebook-Blue Color System

Stop defaulting to sterile pure white (`#FFFFFF`), generic Facebook blue (`#1877F2` / `#3B82F6`), slate-gray borders, and glowing indigo-to-purple AI gradients. Use this skill to select, apply, and verify an intentional, high-contrast color theme built from the 8 curated palettes in this repository.

## When to Use This Skill

- Creating a new website, web app, dashboard, portfolio, or landing page.
- Restyling an existing UI that looks like a generic AI template ("Facebook blue", Bootstrap default blue, or neon purple SaaS slop).
- Generating semantic CSS custom properties with synchronized light and dark modes.
- Auditing a color palette for WCAG 2.1 AA contrast compliance.

## Step 1: Pick a Theme by Product Mood

Choose **one** palette from `references/palettes.json` (or `themes/<id>.css`) that matches the product's personality—never mix multiple palettes randomly on one page:

| Theme ID | Name | Core Swatches | Best For | Default Mode |
| :--- | :--- | :--- | :--- | :--- |
| `sunset` | Sunset | `#EA6113` `#F88F22` `#FBB931` `#FFE3B3` | Creative tools, creator apps, energetic warm landing pages | Dark |
| `cherry-editorial` | Cherry Editorial | `#990012` `#FDF8F5` | Newsrooms, fashion, bold minimalist publications | Light |
| `volt-charcoal` | Volt Charcoal | `#101920` `#FFE715` | Industrial dashboards, sports, high-impact dev tools | Dark |
| `citrus-conservatory` | Citrus Conservatory | `#FE7A25` `#E9E8CA` `#006732` | Indie SaaS, hospitality, botanical & studio brands | Light |
| `nocturne-cyan` | Nocturne Cyan | `#04141E` `#64DBE8` `#FF6D04` | Technical apps, AI tools (without purple slop), telemetry | Dark |
| `wine-heavenly` | Wine & Heavenly | `#930400` `#FFF7E6` `#95BAEB` | Editorial serif sites, heritage brands, calm cultural apps | Light |
| `imperial-gold` | Imperial Gold | `#FFDD00` `#3D0B37` | Luxury showcases, automotive, gaming, expressive launches | Dark |
| `bordo-salon` | Bordo Salon | `#6C151E` `#0F3D3A` `#F5DABF` | Boutique finance, architecture, luxury editorial products | Light |

> **Pixel-verified accuracy note:** Two palettes (`cherry-editorial` and `volt-charcoal`) were pixel-sampled directly from their reference swatches to fix mislabeled hex strings printed on the original social media inspiration cards. Always read hex values from `references/palettes.json` or `themes/*.css`.

## Step 2: Follow the Anti-Slop Surface & Role Rules

Read `references/anti-patterns.md` before writing CSS. Enforce these rules on every page:

1. **Tinted Neutrals Only:** Never pair stark `#FFFFFF` with flat `#F0F2F5` gray and `#1877F2` blue. Use the theme's warm or cool tinted canvas (`--tb-bg`), card surface (`--tb-surface`), and elevated surface (`--tb-surface-elevated`).
2. **One Dominant Surface, One Primary Action, One Accent:** Use `--tb-bg` and `--tb-surface` for ~80% of the viewport, `--tb-primary` for primary buttons and active indicators, and `--tb-accent` / `--tb-secondary` sparingly for badges, highlights, or secondary CTAs.
3. **Always Pair Background + Text Tokens:** Never put arbitrary `#FFFFFF` or `#000000` text on a colored surface. Always pair `--tb-primary` with `--tb-primary-text`, `--tb-secondary` with `--tb-secondary-text`, `--tb-accent` with `--tb-accent-text`, and `--tb-highlight-bg` with `--tb-highlight-text`.
4. **Never Rely on Color Alone:** Always reinforce error, success, and active states with icons, labels, border style, or weight (WCAG 1.4.1).
5. **No Unrequested Purple/Blue Gradients:** Use solid confident blocks, crisp `--tb-border` boundaries, and subtle tonal elevation instead of rainbow glow shadows.

## Step 3: Apply Modern CSS Theming

Include `<meta name="color-scheme" content="light dark">` in `<head>` to minimize flashes of un-themed content, then load either a single theme (`themes/<id>.css`) or all themes (`themes/all-themes.css`) and set `data-theme="<id>"` on `<html>`:

```html
<!doctype html>
<html lang="en" data-theme="citrus-conservatory">
  <head>
    <meta name="color-scheme" content="light dark">
    <link rel="stylesheet" href="themes/all-themes.css">
  </head>
</html>
```

Optionally pin a mode with `data-mode="light"` or `data-mode="dark"` on `<html>`; omit `data-mode` to follow the user's system preference automatically.

All theme stylesheets already wire up:
- `:root` `color-scheme: light dark` with `light-dark()` tokens and `@media (prefers-color-scheme)` fallbacks.
- `accent-color` for native checkboxes, radios, sliders, and progress bars.
- `scrollbar-color` with distinct thumb/track contrast.
- `::selection` highlight colors matching the palette.
- `:focus-visible` outlines using `--tb-primary`.
- `@media (forced-colors: active)` system-color fallbacks for Windows High Contrast mode.

## Step 4: Creating a Custom Palette

If the user supplies custom brand hex colors instead of picking a preset:

1. Sample true RGB/hex values from any provided image rather than trusting printed text labels.
2. Derive tinted `bg`, `surface`, and `surfaceElevated` values for **both** light and dark modes (never invert blindly).
3. Define all 14 semantic tokens (`bg`, `surface`, `surfaceElevated`, `text`, `textMuted`, `border`, `primary`, `primaryText`, `secondary`, `secondaryText`, `accent`, `accentText`, `highlightBg`, `highlightText`).
4. Run the bundled validator before finishing:

```bash
python3 scripts/check_contrast.py references/palettes.json
```

All normal text pairs must meet **≥ 4.5:1**, and UI border pairs must meet **≥ 3.0:1** (WCAG 2.1 AA).

### Dynamic Contrast Fallback (CSS)

When a component accepts arbitrary user-supplied background colors, use `contrast-color()` inside `@supports` with a static fallback `color` declared first:

```css
.chip {
  --chip-bg: var(--tb-accent);
  background-color: var(--chip-bg);
  color: var(--tb-accent-text);
}

@supports (color: contrast-color(red)) {
  .chip--dynamic {
    color: contrast-color(var(--chip-bg));
  }
}
```

## Step 5: Pair an App Icon Theme

Right after picking the color theme, follow [`skills/icon-theme/SKILL.md`](./skills/icon-theme/SKILL.md) (with [`references/icon-themes.json`](./references/icon-themes.json) and [`themes/icon-themes.css`](./themes/icon-themes.css)) to apply **one** matching icon **style grammar** — such as `frosted-glass`, `ink-silhouette`, `obsidian-glow`, `matte-tactile`, `inflated-3d`, `bold-squircle-kit`, `orbital-matte`, or `neon-outline`.

> **Copyright-safe rule:** Never copy, embed, or redistribute third-party app icons. Style original geometric SVG marks or properly licensed open-source icons with the theme's `--tb-*` tokens and surface recipes.

## Verification Checklist

- [ ] No leftover `#1877F2`, `#3B82F6`, `#4F46E5`, `#7C3AED`, `#F0F2F5`, or generic pure-white/blue defaults.
- [ ] `<meta name="color-scheme" content="light dark">` is present in `<head>`.
- [ ] Both light and dark modes look intentional, legible, and distinct.
- [ ] `python3 scripts/check_contrast.py references/palettes.json` reports zero failures.
- [ ] Non-text UI borders and focus rings are clearly visible (≥ 3:1 contrast).
- [ ] One cohesive **icon theme** paired from `references/icon-themes.json` using original/licensed artwork only.
- [ ] Preview tested via `preview/index.html` and `preview/icon-themes.html`.
