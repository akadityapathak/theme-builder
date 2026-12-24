# Anti-Patterns: Fixing the "AI Classic Facebook-Style" Web Theme

AI coding tools frequently converge on the same forgettable look: sterile white cards on a cool gray backdrop with Facebook/Bootstrap blue buttons (`#1877F2`, `#2563EB`, `#3B82F6`) and soft indigo/purple gradients. Use this guide to audit and replace every default tell.

## Common Tells & Direct Replacements

| AI Default Tell | Typical Hexes | Why It Looks Generic | Replace With (`theme-builder`) |
| :--- | :--- | :--- | :--- |
| Facebook-blue primary button | `#1877F2`, `#0866FF`, `#2563EB`, `#3B82F6` | Instantly reads as a generic clone or boilerplate dashboard | `--tb-primary` + `--tb-primary-text` |
| Cool feed-gray page canvas | `#F0F2F5`, `#F3F4F6`, `#E5E7EB` | Sterile, unbranded background with no warmth or identity | `--tb-bg` (palette-tinted canvas) |
| Stark pure-white cards everywhere | `#FFFFFF` on `#F0F2F5` | Flattens visual hierarchy and feels boxy | `--tb-surface` & `--tb-surface-elevated` |
| Indigo-purple AI hero gradient | `#6366F1` → `#A855F7` → `#EC4899` | Overused "AI SaaS" cliché | Crisp tonal surfaces + single bold `--tb-primary` / `--tb-secondary` block (or `sunset` amber gradient where appropriate) |
| Low-contrast slate body/muted text | `#9CA3AF`, `#6B7280` on white | Fails WCAG 4.5:1 and feels washed out | `--tb-text` and `--tb-text-muted` (all AA-verified ≥ 4.5:1) |
| Faint invisible borders | `#E5E7EB` on `#FFFFFF` | Fails WCAG 1.4.11 non-text contrast (3:1) | `--tb-border` (verified ≥ 3.0:1 against both `bg` and `surface`) |
| Unthemed native UI | Default OS blue checkboxes/scrollbars | Breaks palette cohesion immediately | `color-scheme: light dark`, `accent-color: var(--tb-primary)`, `scrollbar-color` |
| Hard-coded white text on bright accents | `#FFFFFF` on yellow/orange/cyan | Unreadable contrast on luminous colors | Always pair `--tb-accent-text` / `--tb-secondary-text` / `--tb-highlight-text` |

## Practical Restyling Workflow

1. **Swap variables first:** Replace hard-coded blues/grays/purples with `--tb-*` semantic tokens from `themes/<id>.css`.
2. **Audit borders & focus states:** Replace hairline `#e5e7eb` inputs with `1px solid var(--tb-border)` and ensure `:focus-visible` uses `--tb-primary`.
3. **Verify both modes:** Toggle `data-mode="light"` and `data-mode="dark"`—never ship a dark mode that just flips `#FFFFFF` to `#000000`.
4. **Check tinted harmony:** Notice how `citrus-conservatory` tints its dark mode in deep forest `#0A1F14` rather than flat black, `nocturne-cyan` anchors in `#04141E` Black Pearl, and `wine-heavenly` rests on `#FFF7E6` Milk instead of harsh `#FFFFFF`.
5. **Preserve semantic meaning without color alone:** Pair status pills/alerts with icons and explicit text labels (`✓ Saved`, `⚠ Needs attention`, `✕ Failed`).
