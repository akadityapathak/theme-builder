---
name: icon-theme
description: Choose and apply a cohesive app icon or UI icon *theme* (frosted glass, ink silhouette, obsidian edge-glow, matte recessed hardware, inflated 3D, expressive squircle badges, orbital satin sphere, or neon tube outline) right after picking a color theme. Defines styling grammar, geometry, lighting, and CSS/SVG rules only—never copies copyrighted icons or third-party artwork.
---

# Icon Theme — Companion Skill to `theme-builder`

After choosing a **color theme** with `theme-builder` (`references/palettes.json`), pick **one** matching **icon theme** from `references/icon-themes.json` so your app icon, feature tiles, and UI icons feel intentionally crafted together instead of mismatched stock clip-art.

> **Originality & Copyright Rule:** This skill defines **visual style grammar only** (shapes, corners, layers, lighting, strokes, and color-token mappings). **Never** copy, embed, trace, or redistribute copyrighted third-party app icons or branded graphics. Always draw original simple geometric marks or use properly licensed open-source icon sets styled with these tokens.

## Step 1: Pick the Matching Icon Theme

Use this recommended pairing after selecting your color theme (or override to match the product's tone):

| Color Theme (`--tb-*`) | Recommended Icon Theme ID | Alternative |
| :--- | :--- | :--- |
| `sunset` | `frosted-glass` | `bold-squircle-kit`, `obsidian-glow` |
| `cherry-editorial` | `ink-silhouette` | `bold-squircle-kit` |
| `volt-charcoal` | `matte-tactile` | `bold-squircle-kit`, `neon-outline` |
| `citrus-conservatory` | `bold-squircle-kit` | `inflated-3d` |
| `nocturne-cyan` | `obsidian-glow` | `orbital-matte`, `neon-outline` |
| `wine-heavenly` | `ink-silhouette` | `frosted-glass` |
| `imperial-gold` | `orbital-matte` | `neon-outline`, `inflated-3d` |
| `bordo-salon` | `matte-tactile` | `ink-silhouette` |

## Step 2: Apply the 8 Icon Theme Archetypes

Load `themes/icon-themes.css` alongside `themes/all-themes.css` (or a single `themes/<id>.css`), and inspect `references/icon-themes.json` for exact rules:

1. **`frosted-glass` — Frosted Glass Duotone**
   - Two overlapping layers: vibrant `--tb-primary`/`--tb-secondary` back shape + translucent frosted front pane (`backdrop-filter: blur(14px)`, `1px` bright rim, hue-matched ambient shadow).
   - Best for UI feature icons & onboarding cards (switch to clean solid/monoline below `16px`).
2. **`ink-silhouette` — High-Contrast Ink Mark**
   - Elevated rounded squircle (`22.5%` radius) holding one bold negative-space silhouette in `--tb-text`, with optional feathered radial motion tails.
   - Scales effortlessly from `16px` favicons to `1024px` launcher icons.
3. **`obsidian-glow` — Obsidian Edge-Glow**
   - Glossy deep-dark squircle with a crisp upper glass rim, internal bottom-edge aurora glow driven by `--tb-primary`, and a sharp centered geometric glyph (e.g., tapered vertical bars).
4. **`matte-tactile` — Matte Recessed Hardware**
   - Anodized matte dark squircle with top-down studio light, a sunken recessed pill bezel (`inset` shadow), and crisp accent glyphs resting inside the tray.
5. **`inflated-3d` — Playful Inflated 3D**
   - Saturated pillowed squircle with smooth glossy top-left specular shading, chunky sculpted forms, and soft contact shadows.
6. **`bold-squircle-kit` — Expressive Squircle Badges**
   - Strict unified squircle grid (`22.5%` radius), generous `15–22%` safe padding, and **one** dominant focal silhouette per tile so varied backgrounds stay cohesive.
7. **`orbital-matte` — Orbital Satin Sphere**
   - Open-canvas matte dark core sphere (no squircle frame) wrapped by a swooping glossy gradient orbital ribbon with proper front/back depth occlusion.
8. **`neon-outline` — Neon Tube Outline**
   - Open-canvas dark background with uniform monoline rounded outline icons (`2.0–2.5px` stroke, round caps & joins) plus tight double-layered `--tb-primary` glow.

## Step 3: Consistency & Accessibility Rules

1. **One icon theme per surface:** Never mix `inflated-3d`, `neon-outline`, and `matte-tactile` inside the same toolbar or dock.
2. **Optical sizing fallback:** Glass blurs, inset bays, and neon blooms lose clarity at `16px`. Always simplify to crisp solid or monoline silhouettes for small favicons and compact table actions.
3. **Color-token driven:** Bind fills, glows, and strokes to `--tb-primary`, `--tb-secondary`, `--tb-accent`, `--tb-text`, and `--tb-surface-elevated` so switching light/dark or color themes updates every icon automatically.
4. **Forced Colors Mode safe:** Keep semantic `<svg>` labels (`aria-label` or `aria-hidden="true"` when decorative) and preserve `@media (forced-colors: active)` flat fallbacks already included in `themes/icon-themes.css`.
5. **No raw copyrighted assets:** When generating icons for a user's app, create original geometric SVGs or prompt an image/vector workflow using the style descriptor from `references/icon-themes.json` — never copy existing commercial app icons.

## Quick HTML/CSS Snippet

```html
<div class="tb-icon tb-icon--obsidian-glow" aria-label="Audio engine">
  <svg viewBox="0 0 64 64" fill="currentColor" aria-hidden="true">
    <ellipse cx="14" cy="32" rx="2.5" ry="9" opacity="0.35" />
    <ellipse cx="23" cy="32" rx="3" ry="16" opacity="0.68" />
    <ellipse cx="32" cy="32" rx="3.4" ry="22" opacity="1" />
    <ellipse cx="41" cy="32" rx="3" ry="16" opacity="0.68" />
    <ellipse cx="50" cy="32" rx="2.5" ry="9" opacity="0.35" />
  </svg>
</div>
```

## Verification Checklist

- [ ] One cohesive icon theme chosen from `references/icon-themes.json` matching the active color theme.
- [ ] All artwork is original geometric SVG/CSS or properly licensed — zero copyrighted app icons copied.
- [ ] Icon tints use `--tb-*` variables (no leftover hard-coded `#1877F2` blue or random neon purple).
- [ ] Small sizes (`≤ 20px`) remain legible without muddy blur or excessive glow.
- [ ] Previewed in `preview/icon-themes.html` across both light and dark modes.
