# Product: mashup

## Surface & Mode
- Platform: web page on the local machine (127.0.0.1:8540, also on a private network); standalone and framed in a dashboard (`HUB_ORIGIN`, `in-hub`, hub-owned theme).
- Mode: Operate (prepare two songs, mix them live in the browser, export an MP3).

## Users & Job
- Primary user: one person making mashups on Linux who wants the vocals of one song over the beat of another without a DAW.
- Core job: drop two songs, wait for separation and tempo/key matching, then play and adjust the mix and export.
- Day-1 experience: an empty archive with one clear action ("New mashup"); a failed or preparing mashup shows what went wrong or which step is running and the repair action.

## Mental Model (<= 4 objects)
1. Archive (sidebar): every mashup with its state, date and export count; "New mashup" at the head.
2. Player (sticky transport): play/pause, vocals/beat solo, waveform with loop seams, export.
3. Mix controls: Line-up, Loop (bar overview), Tempo & key, Beat, Vocals, Space (reverb and echo), with presets and reset.
4. Exports: rendered MP3 rows that can be played, downloaded, reused as settings or deleted.

## Real Volume & Constraints (measured 2026-12-28 on the live instance)
- 2 mashups, both ready, 6 and 1 exports; 3 built-in presets, 0 custom presets; 2 sources per mashup.
- 30 mix controls across 6 groups, 3 preset buttons, 2 tempo choices, up to 3 final-tempo modes.
- Preserved capabilities: every action, endpoint, dialog, keyboard path (Space play/pause, waveform arrows, typed values Enter/Escape/arrows), CLI verb and hub embedding (`HUB_ORIGIN`, `in-hub`, `{hub: "ready"}` / `{hub: "theme"}`) stays reachable.
- Cut or folded from primary view: hover hints stay on labels (tap shows the toast on touch); rare destructive actions stay in confirm dialogs; failed mashups show the repair form in place.

## Surfaces
- Theme follows the system or the framing hub; light and dark.
- Touch 390 / 448: 44 px targets, 16 px inputs, no horizontal scroll; keyboard: visible focus, Escape closes dialogs, switches and sliders work from the keyboard.
