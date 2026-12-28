"""Static checks on the mashup page: neutral token-only chrome with readable contrast, hidden file inputs behind
file buttons, one SVG icon set, switch rows, touch sizes, no Unicode icon glyphs or middle-dot chains, and every
control still present."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
HTML = (WEB / "index.html").read_text()
CSS = (WEB / "style.css").read_text()
UI = (WEB / "ui.css").read_text()
JS = (WEB / "app.js").read_text()
HUB = (WEB / "hub.js").read_text()
ALL = {"html": HTML, "style.css": CSS, "ui.css": UI, "app.js": JS}


def tokens(text):
    out = {}
    for m in re.finditer(r"--([\w-]+)\s*:\s*([^;]+);", text):
        out[m.group(1)] = m.group(2).strip()
    return out


LIGHT = tokens(UI.split(':root[data-theme="dark"]')[0])
DARK = tokens(UI.split(':root[data-theme="dark"]')[1].split("@media")[0])


def lum(hex_):
    r, g, b = [int(hex_.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def blend(rgba, base):
    nums = [float(x) for x in re.findall(r"[\d.]+", rgba)[:4]]
    r, g, b, a = nums
    fr = [int(base.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{round(fr[i] * (1 - a) + (r, g, b)[i] * a):02x}" for i in range(3))


class TokensAndContrast(unittest.TestCase):
    def test_design_contract_documented(self):
        self.assertIn("# Product: mashup", (ROOT / "PRODUCT.md").read_text())
        d = (ROOT / "DESIGN.md").read_text()
        for key in ("#f5f5f6", "#141414", "bg-canvas", "text-muted", "action-primary", "accent"):
            self.assertIn(key, d)
        self.assertIn("--bg:#f5f5f6", UI)
        self.assertIn("--bg:#141414", UI)
        self.assertIn("--mut:#5f5f64", UI)
        self.assertIn("--mut:#a3a3a7", UI)
        self.assertTrue((ROOT / "docs/screenshot.png").stat().st_size > 10000)
        self.assertIn("docs/screenshot.png", (ROOT / "README.md").read_text())

    def test_no_raw_colour_outside_token_declarations(self):
        literal = re.compile(r"(#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\()")
        for name in ("style.css", "ui.css"):
            text = ALL[name]
            for i, line in enumerate(text.splitlines(), 1):
                s = line.strip()
                if not s or s.startswith(("/*", "*")) or s.startswith("--") or re.match(r"^--[\w-]+\s*:", s):
                    continue
                if "data:image" in line:
                    continue
                code = re.sub(r"/\*.*?\*/", "", line)
                self.assertIsNone(literal.search(code), f"{name}:{i} raw colour outside tokens: {line}")
            self.assertNotIn("background:#000", text.replace(" ", ""), name)
            self.assertNotIn("#000000", text, name)

    def test_text_and_status_contrast_in_both_themes(self):
        for theme, tok in (("light", LIGHT), ("dark", DARK)):
            for bg in ("bg", "card", "side"):
                for fg in ("fg", "mut"):
                    c = contrast(tok[fg], tok[bg])
                    self.assertGreaterEqual(c, 4.5, f"{theme} {fg} on {bg}: {c:.2f}")
            for state, chip in (("ok", "okb"), ("warn", "warnb"), ("bad", "badb"), ("run", "runb")):
                c = contrast(tok[state], blend(tok[chip], tok["card"]))
                self.assertGreaterEqual(c, 4.5, f"{theme} {state} on {chip}: {c:.2f}")
            self.assertGreaterEqual(contrast(tok["action-ink"], tok["action"]), 7)
            self.assertGreaterEqual(contrast(tok["acc"], tok["card"]), 4.5, f"{theme} accent on card")
            self.assertGreaterEqual(contrast(tok["acc"], tok["bg"]), 3, f"{theme} accent on canvas")

    def test_no_text_below_12px(self):
        sizes = []
        for name in ("style.css", "ui.css"):
            for m in re.finditer(r"font(?:-size)?\s*:\s*[^;}]*?(\d+(?:\.\d+)?)px", ALL[name]):
                sizes.append((name, float(m.group(1))))
        for m in re.finditer(r"g\.font\s*=\s*[^;]*?(\d+(?:\.\d+)?)px", JS):
            sizes.append(("app.js canvas", float(m.group(1))))
        self.assertTrue(sizes)
        for name, size in sizes:
            self.assertGreaterEqual(size, 12, f"{name} declares {size}px text")

    def test_no_heavy_or_tracked_uppercase_or_layout_motion(self):
        for name in ("style.css", "ui.css"):
            text = ALL[name]
            flat = re.sub(r"\s+", "", text)
            self.assertNotIn("font-weight:700", flat)
            self.assertNotIn("font-weight:800", flat)
            self.assertNotIn("font-weight:900", flat)
            self.assertNotIn("text-transform:uppercase", flat)
            self.assertNotIn("transition:all", flat)
            self.assertNotIn("linear-gradient", flat)
            self.assertNotIn("radial-gradient", flat)
            self.assertIsNone(re.search(r"transition:[^;}]*\b(width|height|top|left|right|bottom|margin|padding)\b", text), name)
            self.assertNotIn("border-left:4px", flat)


class ControlsAndStates(unittest.TestCase):
    def test_file_inputs_are_hidden_behind_file_buttons(self):
        self.assertNotIn("<select", HTML.lower())
        inputs = re.findall(r'<input\b[^>]*type="file"[^>]*>', HTML)
        self.assertEqual(len(inputs), 4)
        for tag in inputs:
            self.assertIn(" hidden", tag, tag)
        self.assertEqual(HTML.count("data-file-for="), 4)
        self.assertEqual(HTML.count('class="file-name"'), 4)
        for need in ("refreshFiles", 'data-file-for', 'input[type=file]', "closest(\"form\")", ".file-name", "Change file", "Choose file"):
            self.assertIn(need, JS)
        self.assertNotIn('type="checkbox"', HTML)
        self.assertIn("data-file-for", HTML)

    def test_follow_is_a_switch_button_with_aria_checked(self):
        self.assertIn('role="switch" aria-checked="true" id="follow"', JS)
        self.assertIn('getAttribute("aria-checked") === "true"', JS)
        self.assertIn('setAttribute("aria-checked"', JS)
        self.assertIn(".switch-row", UI)
        self.assertIn(".sw-track", UI)
        self.assertIn("min-height:44px", UI)

    def test_icons_are_single_stroke_svg_no_unicode_glyph_or_dot_chain(self):
        self.assertRegex(UI, r"svg\.i\{[^}]*stroke-width:1\.6")
        svgs = re.findall(r"<svg[^>]*>", HTML)
        self.assertGreaterEqual(len(svgs), 8)
        for tag in svgs:
            self.assertIn('viewBox="0 0 24 24"', tag)
            self.assertIn('class="i"', tag)
        self.assertIn('class="i" viewBox="0 0 24 24"', JS)
        banned = "✕✖✗✘⋯⋮🔔▸▾▹▻◀▶⚡🚀✨🎉🔥💡🎯📌🛠⚙🔍👁✓‹→"
        for name, text in ALL.items():
            for ch in banned:
                self.assertNotIn(ch, text, f"{name} uses glyph {ch!r}")
            self.assertNotIn("—", text, f"{name} has an em-dash")
            self.assertNotIn(" · ", text, f"{name} has a middle-dot chain")
        self.assertNotIn("::after{content:\"✓\"", CSS)

    def test_touch_targets_reduced_motion_and_elevation(self):
        for css in (UI, CSS):
            self.assertIn("prefers-reduced-motion", css)
        self.assertIn("@media (pointer:coarse)", UI)
        self.assertRegex(UI, r"@media \(pointer:coarse\)\{[\s\S]*min-height:44px")
        for need in ("#p-name{min-height:44px}", ".side-head .btn{min-height:44px}", ".rst{width:44px;height:44px}", ".r-play{width:44px;height:44px}"):
            self.assertIn(need, CSS)
        self.assertIn("--shadow:none", UI)
        self.assertNotIn("box-shadow:var(--shadow)", CSS)

    def test_empty_and_error_states_and_steps(self):
        self.assertIn("No mashup yet", HTML)
        self.assertIn("data-open-new", HTML)
        self.assertIn('id="p-error"', HTML)
        self.assertIn('id="btn-retry"', HTML)
        self.assertIn('id="p-prep"', HTML)
        self.assertIn("step-ico", JS)
        self.assertIn("Retry", HTML)

    def test_hub_protocol_kept(self):
        self.assertIn('postMessage({ hub: "ready" }', HUB)
        self.assertIn("dataset.theme", HUB)
        self.assertIn("in-hub", HUB)
        self.assertIn(".in-hub", CSS)


class NothingLost(unittest.TestCase):
    IDS = ("btn-new", "list", "empty", "project", "btn-back", "p-name", "p-status", "p-chips", "p-error",
           "p-error-step", "btn-retry", "p-error-text", "form-fix", "fix-err", "p-prep", "p-steps", "p-ready",
           "btn-play", "ic-play", "ic-pause", "t-now", "wave", "wave-c", "playhead", "t-end", "btn-export",
           "mutes", "loading", "presets", "btn-save-preset", "btn-del-preset", "btn-reset", "controls", "r-count",
           "r-list", "btn-delete", "dlg-new", "form-new", "new-err", "btn-cancel-new", "btn-create", "dlg-preset",
           "form-preset", "preset-hint", "btn-cancel-preset", "dlg-confirm", "dlg-c-title", "dlg-c-text", "toast")

    def test_page_ids_and_controls_kept(self):
        for i in self.IDS:
            self.assertIn(f'id="{i}"', HTML, f"missing #{i}")
        for field in ("voice_url", "voice_file", "instru_url", "instru_file", "name"):
            self.assertIn(f'name="{field}"', HTML, f"missing field {field}")

    def test_dynamic_controls_and_actions_kept(self):
        for need in ('id="ft-bpm"', 'id="ft-mode"', 'id="ft-info"', 'id="semi"', 'id="semi-key"', 'id="bsemi"',
                     'id="bsemi-key"', 'id="follow"', 'id="apply-row"', 'id="apply-what"', 'id="btn-apply-pitch"',
                     'id="speed"', 'id="btn-entry"', 'id="lineup-sum"', 'id="overview"', 'id="ov-c"', 'id="loop-ctl"',
                     'data-k="${key}"', "GROUPS", "PRESETS", "setMany", "shiftBeats", "reprocess", "exportMp3",
                     "confirmBox", "renderRenders", "pickLoop", "entryTime", "numField"):
            self.assertIn(need, JS, need)
        for need in ("/api/projects", "/api/presets", "/api/uploads", "/reprocess", "/render", "/files/",
                     "ArrowLeft", "ArrowRight", "Home", "End", "Space", "Escape", "Enter"):
            self.assertIn(need, JS, need)
        self.assertIn("Line-up", JS)
        self.assertIn("Tempo & key", JS)
        self.assertIn("Space", JS)


if __name__ == "__main__":
    unittest.main()
