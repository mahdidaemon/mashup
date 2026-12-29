---
name: mashup
mode: operate
colors:
  bg-rail: { light: "#f5f5f5", dark: "#050505" }
  bg-canvas: { light: "#fcfcfc", dark: "#09090b" }
  bg-sidebar: { light: "#f5f5f5", dark: "#050505" }
  bg-surface: { light: "#f1f1f2", dark: "#121215" }
  bg-recessed: { light: "#f2f2f4", dark: "#0e0e11" }
  bg-control: { light: "rgba(9,9,11,0.06)", dark: "#1b1b1f" }
  border-hairline: { light: "rgba(9,9,11,0.08)", dark: "rgba(255,255,255,0.08)" }
  border-strong: { light: "rgba(9,9,11,0.15)", dark: "rgba(255,255,255,0.15)" }
  text-primary: { light: "#09090b", dark: "#fafafa" }
  text-muted: { light: "#52525b", dark: "#a1a1aa" }
  text-dim: { light: "#63636e", dark: "#82828c" }
  action-primary: { light: "#09090b", dark: "#fafafa" }
  action-primary-ink: { light: "#fafafa", dark: "#09090b" }
  ok: { light: "#166534", dark: "#22c55e" }
  warn: { light: "#92400e", dark: "#f59e0b" }
  danger: { light: "#b91c1c", dark: "#f87171" }
typography:
  body: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif"
  mono: "'Geist Mono', ui-monospace, 'SF Mono', SFMono-Regular, Menlo, Consolas, monospace"
  weights: [400, 500, 600]
  scale: "title 24/600, section 14/600, body 14/400, label 13/500, meta 12/400"
spacing: [4, 8, 10, 12, 14, 16, 20, 24, 32]
radii:
  control: "8px"
  surface: "12px"
  modal: "14px"
  chip: "6px"
icons: "inline Lucide-style SVG · 1.6px stroke · 14/16px · currentColor"
---

# Design System: mashup

## North Star
A quiet mixing desk: neutral chrome so the two waveforms and the loop overview carry the signal, with one neutral primary action per view and red only on a real failure or destructive confirm.

## Chrome vs Moments
- **Chrome (95 %)**: Harness Design System v2.1 ("Monochrome Precision", Grok Bot style) — light rail `#f5f5f5`, canvas `#fcfcfc`, surface `#f1f1f2`; dark rail `#050505`, canvas `#09090b`, surface `#121215`, borders 8-15 % opacity, zero dark-mode shadows, zero decorative blue, primary action solid neutral (`#fafafa` / `#09090b` dark, `#09090b` / `#fafafa` light).
- **Open Canvas**: flat lists (`.renders`) sit directly on `--bg` separated by hairlines; `--card` (`#121215` / `#f1f1f2`) is kept for the sticky transport, audio mixer panels, modals, and toasts.
- **Moment signature**: the waveform lanes and the beat overview, plus quiet state pills and the custom-preset dot.

## Token Intent (when to use / never)
- `action-primary`: one solid neutral action per view (New mashup on empty, Play, Apply, Create, Save). Sidebar controls and secondary buttons stay quiet.
- `ok` / `warn` / `danger`: real state only (ready, failed, off key), as dot, text or quiet tinted chip.
- `mono`: `Geist Mono` (`tabular-nums`) for timecodes, render counts/durations, numeric slider values, and error details; never on labels.

## Controls & Components
- Buttons: 36 px desktop (44 px touch), radius 8, weight 500. Segmented controls: neutral recessed track, selected segment on the raised neutral surface.
- Pickers and uploads: native file inputs are hidden behind a "Choose file" button that shows the chosen file name; no native select exists in this app.
- Sliders: neutral track and thumb with token colors, focus ring in neutral ink; stepped controls keep the − / value / + order.
- Dialogs are the only elevated layer; switches are 44 px rows with role=switch and aria-checked.

## References Measured (2026-12-29)
- `saddlery/template/ui/tokens.css`: Harness Design System v2.1 ("Monochrome Precision", Grok Bot style) canonical tokens and Geist / Geist Mono fonts.
- `emoubarak/agentdesk` `DESIGN.md` and `emoubarak/camera-studio` `DESIGN.md`: neutral ramps, picker/switch patterns, 44 px touch sizes.

## Non-negotiable Don'ts
- Zero raw color or font outside the token blocks (`:root`, `[data-theme]`, dark media block); zero decorative blue.
- Zero Unicode glyph or emoji as a UI icon; zero native file input visible.
- Zero uppercase + tracked eyebrows, zero weight 800/900, zero em-dash or "A · B · C" chains in UI copy.
- Zero card-in-card, zero colored left stripe, zero shadow on dark cards.
- Text stays readable: muted and dim at least 4.5:1 on canvas and surface in both themes; nothing below 12 px.
