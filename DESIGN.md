---
name: mashup
mode: operate
colors:
  bg-canvas: { light: "#f5f5f6", dark: "#141414" }
  bg-sidebar: { light: "#efeff1", dark: "#141414" }
  bg-surface: { light: "#ffffff", dark: "#1a1a1a" }
  bg-recessed: { light: "#f1f1f3", dark: "#181818" }
  bg-control: { light: "rgba(20,20,20,0.06)", dark: "rgba(255,255,255,0.07)" }
  border-hairline: { light: "rgba(20,20,20,0.075)", dark: "rgba(255,255,255,0.065)" }
  border-strong: { light: "rgba(20,20,20,0.13)", dark: "rgba(255,255,255,0.11)" }
  text-primary: { light: "#1c1c1e", dark: "#f2f2f2" }
  text-muted: { light: "#5f5f64", dark: "#a3a3a7" }
  text-faint: { light: "#6c6c71", dark: "#8c8c91" }
  action-primary: { light: "#1a1a1a", dark: "#f0f0f0" }
  action-primary-ink: { light: "#ffffff", dark: "#141414" }
  accent: { light: "#0071e3", dark: "#2f8fff" }
  ok: { light: "#186f3b", dark: "#4cc38a" }
  warn: { light: "#9a4d00", dark: "#e8a13d" }
  danger: { light: "#bd261f", dark: "#ff6b63" }
typography:
  body: "InterVar, -apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Segoe UI', system-ui, sans-serif"
  mono: "ui-monospace, 'SF Mono', Menlo, monospace"
  weights: [400, 500, 600]
  scale: "title 24/600, section 14/600, body 14/400, label 13/500, meta 12/400"
spacing: [4, 8, 10, 12, 14, 16, 20, 24, 32]
radii:
  control: "8px"
  card: "14px"
  modal: "16px"
  chip: "6px"
icons: "inline Lucide-style SVG · 1.6px stroke · 14/16px · currentColor"
---

# Design System: mashup

## North Star
A quiet mixing desk: neutral chrome so the two waveforms and the loop overview carry the color, with one neutral primary action per view and red only on a real failure or destructive confirm.

## Chrome vs Moments
- **Chrome (95 %)**: one neutral ramp per theme (light canvas `#f5f5f6`, surface `#ffffff`; dark canvas `#141414`, surface `#1a1a1a`), borders 6.5-13 % opacity, zero card shadows, primary action solid neutral.
- **Moment signature**: the waveform lanes and the beat overview (accent for vocals and the chosen loop, muted beat), plus quiet state pills and the custom-preset dot.

## Token Intent (when to use / never)
- `action-primary`: one solid neutral action per view (New mashup on empty, Play, Apply, Create, Save). Sidebar controls and secondary buttons stay quiet.
- `accent`: links, focus ring, waveform drawing, custom-preset dot, selected reset icon. Never as a fill on cards, rows, mode buttons or pressed toggles.
- `ok` / `warn` / `danger` / `run`: real state only (ready, failed, preparing, off key), as dot, text or quiet tinted chip.
- `mono`: error details and code only; never on labels.

## Controls & Components
- Buttons: 36 px desktop (44 px touch), radius 8, weight 500. Segmented controls: neutral recessed track, selected segment on the raised neutral surface.
- Pickers and uploads: native file inputs are hidden behind a "Choose file" button that shows the chosen file name; no native select exists in this app.
- Sliders: neutral track and thumb with token colors, focus ring in accent; stepped controls keep the − / value / + order.
- Dialogs are the only elevated layer; switches are 44 px rows with role=switch and aria-checked.

## References Measured (2026-12-28)
- `emoubarak/agentdesk` `DESIGN.md` and commits `7697eff`, `b7d948b`, `a22c8db` (the product-design pass this refonte follows): neutral ramps, picker/switch patterns, 44 px touch sizes.
- `emoubarak/camera-studio` `DESIGN.md` (same pass, same day): shared neutral token names and contrast calibration.

## Non-negotiable Don'ts
- Zero raw color or font outside the token blocks (`:root`, `[data-theme]`, dark media block).
- Zero Unicode glyph or emoji as a UI icon; zero native file input visible.
- Zero uppercase + tracked eyebrows, zero weight 800/900, zero em-dash or "A · B · C" chains in UI copy.
- Zero card-in-card, zero colored left stripe, zero shadow on dark cards.
- Text stays readable: muted and faint at least 4.5:1 on canvas and surface in both themes; nothing below 12 px.
