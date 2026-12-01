#!/usr/bin/env python3
"""Regenerate the figures in docs/assets/figures/ from the toy models.

Run from the repository root:

    python3 tools/make_figures.py                  # all figures, dark (the site's default color scheme)
    python3 tools/make_figures.py dilution         # only figures whose name contains "dilution"
    python3 tools/make_figures.py --theme light    # the same figures on a light surface

Each figure except the timescales figure is drawn from the JSON a model prints with --json, so
those pictures cannot drift from the numbers. The timescales figure is drawn from values typed in
below (TIMESCALES), taken from the research record. Standard library only; the output is static SVG.

Style: one surface (dark by default, to match the site's dark color scheme; light on request),
thin 2px lines, hairline grid, a legend whenever there are two or more series, a few direct labels,
and text in ink colours (never in the series colour). Series colours are the first slots of a
palette checked for colour-vision-deficiency separation, with a separate step of the same hues for
each surface; ordered families use a single-hue ramp.
Every figure has a data table beside it on the site, because a static image
cannot offer hover read-outs.
"""

import json
import math
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
OUT = ROOT / "docs" / "assets" / "figures"

# Each theme is a complete set of colors. SERIES are categorical slots 1 to 4 in fixed order; RAMP is one hue
# in four steps for ordered families, running from the step that recedes into the surface (the lowest value)
# to the step that stands out most. REFERENCE draws reference lines (bounds, thresholds).
# Both themes were checked with the data-viz palette validator against their own surface.
THEMES = {
    "dark": {
        "SURFACE": "#1a1a19", "INK": "#f0efec", "INK_SECONDARY": "#c3c2b7", "INK_MUTED": "#898781",
        "GRID": "#2c2c2a", "AXIS": "#383835", "BORDER": "#313130",
        "SERIES": ["#3987e5", "#d95926", "#199e70", "#c98500"],
        "RAMP": ["#184f95", "#2a78d6", "#6da7ec", "#b7d3f6"],
        "REFERENCE": "#898781",
    },
    "light": {
        "SURFACE": "#fcfcfb", "INK": "#0b0b0b", "INK_SECONDARY": "#52514e", "INK_MUTED": "#6f6d68",
        "GRID": "#e1e0d9", "AXIS": "#c3c2b7", "BORDER": "#e4e3dd",
        "SERIES": ["#2a78d6", "#eb6834", "#1baf7a", "#eda100"],
        "RAMP": ["#86b6ef", "#3987e5", "#1c5cab", "#0d366b"],
        "REFERENCE": "#898781",
    },
}
DEFAULT_THEME = "dark"


def use_theme(name):
    """Point the color constants at one theme. Figures read them when drawn, so call this before drawing."""
    globals().update(THEMES[name])


use_theme(DEFAULT_THEME)
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


# ----------------------------------------------------------------------------
# Small SVG helpers
# ----------------------------------------------------------------------------

def esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def fmt(value):
    """Coordinate formatting: two decimals, no trailing zeros."""
    text = "%.2f" % value
    return text.rstrip("0").rstrip(".") if "." in text else text


def text_width(text, size):
    """Rough width of a string in the UI sans at a given size, for layout only."""
    return 0.56 * size * len(str(text))


def text(x, y, content, size=12, fill=None, anchor="start", weight="400", extra=""):
    fill = fill or INK_SECONDARY
    return ('<text x="%s" y="%s" font-size="%s" fill="%s" text-anchor="%s" font-weight="%s"%s>%s</text>'
            % (fmt(x), fmt(y), size, fill, anchor, weight, (" " + extra) if extra else "", esc(content)))


def nice_ticks(low, high, target=5):
    """Round tick positions covering [low, high]."""
    span = high - low
    if span <= 0:
        return [low]
    raw = span / max(1, target)
    magnitude = 10 ** math.floor(math.log10(raw))
    for multiple in (1, 2, 2.5, 5, 10):
        step = multiple * magnitude
        if raw <= step:
            break
    first = math.ceil(low / step - 1e-9) * step
    ticks = []
    value = first
    while value <= high + 1e-9 * span:
        ticks.append(0.0 if abs(value) < 1e-12 else round(value, 10))
        value += step
    return ticks


def tick_label(value):
    if abs(value) >= 1000:
        return "{:,.0f}".format(value)
    text_value = "%.3f" % value
    text_value = text_value.rstrip("0").rstrip(".")
    return text_value if text_value not in ("-0", "") else "0"


class Panel:
    """One plot area with linear or logarithmic axes."""

    def __init__(self, x, y, width, height, x_range, y_range, x_log=False, y_log=False):
        self.x, self.y, self.width, self.height = x, y, width, height
        self.x_range, self.y_range = x_range, y_range
        self.x_log, self.y_log = x_log, y_log
        self.parts = []

    def _scale(self, value, low, high, log):
        if log:
            return (math.log10(value) - math.log10(low)) / (math.log10(high) - math.log10(low))
        return (value - low) / (high - low)

    def px(self, value):
        return self.x + self.width * self._scale(value, self.x_range[0], self.x_range[1], self.x_log)

    def py(self, value):
        return self.y + self.height * (1.0 - self._scale(value, self.y_range[0], self.y_range[1], self.y_log))

    def y_axis(self, ticks=None, labels=None, title=None):
        ticks = ticks if ticks is not None else nice_ticks(self.y_range[0], self.y_range[1])
        for index, tick in enumerate(ticks):
            y = self.py(tick)
            is_base = abs(tick - self.y_range[0]) < 1e-12
            self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                              % (fmt(self.x), fmt(y), fmt(self.x + self.width), fmt(y), AXIS if is_base else GRID))
            label = labels[index] if labels else tick_label(tick)
            self.parts.append(text(self.x - 8, y + 4, label, size=11, fill=INK_MUTED, anchor="end",
                                   extra='font-variant-numeric="tabular-nums"'))
        if title:
            self.parts.append(text(self.x - 8, self.y - 12, title, size=11, fill=INK_MUTED, anchor="start",
                                   extra='transform="translate(%s 0)"' % fmt(-self.left_gutter())))

    def left_gutter(self):
        return 40

    def x_axis(self, ticks=None, labels=None, title=None):
        ticks = ticks if ticks is not None else nice_ticks(self.x_range[0], self.x_range[1])
        base = self.y + self.height
        self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                          % (fmt(self.x), fmt(base), fmt(self.x + self.width), fmt(base), AXIS))
        for index, tick in enumerate(ticks):
            x = self.px(tick)
            self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                              % (fmt(x), fmt(base), fmt(x), fmt(base + 4), AXIS))
            label = labels[index] if labels else tick_label(tick)
            self.parts.append(text(x, base + 18, label, size=11, fill=INK_MUTED, anchor="middle",
                                   extra='font-variant-numeric="tabular-nums"'))
        if title:
            self.parts.append(text(self.x + self.width / 2, base + 38, title, size=11, fill=INK_MUTED, anchor="middle"))

    def heading(self, content, legend_rows=0):
        """Panel title, raised to leave room for legend_rows lines of legend beneath it."""
        self.parts.append(text(self.x, self.y - 18 - 18 * legend_rows - (4 if legend_rows else 0), content,
                               size=12.5, fill=INK, weight="600"))

    def legend(self, entries, stacked=False):
        rows = len(entries) if stacked else 1
        svg, _ = legend(self.x, self.y - 14 - 18 * (rows - 1), entries, stacked=stacked)
        self.parts.append(svg)

    def line(self, xs, ys, color, name, width=2, end_dot=True):
        points = " ".join("%s,%s" % (fmt(self.px(a)), fmt(self.py(b))) for a, b in zip(xs, ys))
        self.parts.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" '
                          'stroke-linecap="round"><title>%s</title></polyline>' % (points, color, width, esc(name)))
        if end_dot:
            self.dot(xs[-1], ys[-1], color, name)

    def dot(self, x_value, y_value, color, name, radius=4):
        self.parts.append('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="2"><title>%s</title></circle>'
                          % (fmt(self.px(x_value)), fmt(self.py(y_value)), radius, color, SURFACE, esc(name)))

    def reference_line(self, y_value, label, align="end"):
        y = self.py(y_value)
        self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                          % (fmt(self.x), fmt(y), fmt(self.x + self.width), fmt(y), REFERENCE))
        x = self.x + self.width - 4 if align == "end" else self.x + 4
        self.parts.append(text(x, y - 5, label, size=11, fill=INK_SECONDARY, anchor=align))

    def label(self, x_value, y_value, content, dx=0, dy=0, anchor="start", size=11.5):
        self.parts.append(text(self.px(x_value) + dx, self.py(y_value) + dy, content, size=size,
                               fill=INK_SECONDARY, anchor=anchor))

    def x_grid(self, ticks, top=None, bottom=None):
        """Vertical hairlines at the given x values, between top and bottom (pixels; default the panel)."""
        top = self.y if top is None else top
        bottom = self.y + self.height if bottom is None else bottom
        for tick in ticks:
            x = self.px(tick)
            self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                              % (fmt(x), fmt(top), fmt(x), fmt(bottom), GRID))

    def range_mark(self, low, high, y, color, name):
        """A single value as a dot, or a range as a short 2px line with a dot at each end, at pixel row y."""
        x0, x1 = self.px(low), self.px(high)
        if high > low:
            self.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" stroke-linecap="round">'
                              '<title>%s</title></line>' % (fmt(x0), fmt(y), fmt(x1), fmt(y), color, esc(name)))
        for x in ((x0, x1) if high > low else (x0,)):
            self.parts.append('<circle cx="%s" cy="%s" r="4" fill="%s" stroke="%s" stroke-width="2"><title>%s</title></circle>'
                              % (fmt(x), fmt(y), color, SURFACE, esc(name)))
        return x0, x1

    def render(self):
        return "\n".join(self.parts)


def legend(x, y, entries, stacked=False, row_height=18):
    """Line-and-dot keys, in a row or stacked. entries = [(color, label), ...]. Returns (svg, extent)."""
    parts = []
    cursor_x, cursor_y = x, y
    for color, label in entries:
        parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                     % (fmt(cursor_x), fmt(cursor_y - 4), fmt(cursor_x + 18), fmt(cursor_y - 4), color))
        parts.append('<circle cx="%s" cy="%s" r="3.5" fill="%s" stroke="%s" stroke-width="1.5"/>'
                     % (fmt(cursor_x + 9), fmt(cursor_y - 4), color, SURFACE))
        parts.append(text(cursor_x + 24, cursor_y, label, size=11.5, fill=INK_SECONDARY))
        if stacked:
            cursor_y += row_height
        else:
            cursor_x += 24 + text_width(label, 11.5) + 22
    return "\n".join(parts), (cursor_y - y) if stacked else (cursor_x - x)


SUPERSCRIPT = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def decade(exponent):
    """Label for 10 to an integer power, with Unicode superscripts: decade(-12) -> '10⁻¹²'."""
    if exponent == 0:
        return "1"
    if exponent == 1:
        return "10"
    return "10" + str(exponent).translate(SUPERSCRIPT)


def figure(width, height, title, subtitle, body, description):
    """Wrap panels in a complete SVG document."""
    head = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
        'aria-labelledby="fig-title fig-desc" font-family="%s">' % (width, height, width, height, FONT),
        '<title id="fig-title">%s</title>' % esc(title),
        '<desc id="fig-desc">%s</desc>' % esc(description),
        '<rect x="0.5" y="0.5" width="%d" height="%d" rx="8" fill="%s" stroke="%s"/>' % (width - 1, height - 1, SURFACE, BORDER),
        text(24, 32, title, size=15, fill=INK, weight="600"),
    ]
    if subtitle:
        head.append(text(24, 52, subtitle, size=12, fill=INK_SECONDARY))
    return "\n".join(head) + "\n" + body + "\n</svg>\n"


# ----------------------------------------------------------------------------
# Data
# ----------------------------------------------------------------------------

_CACHE = {}


def model(prefix):
    """Run one model with --json and return its parsed output."""
    if prefix in _CACHE:
        return _CACHE[prefix]
    matches = sorted(MODELS.glob(prefix + "_*.py"))
    if not matches:
        raise SystemExit("model %s not found in %s" % (prefix, MODELS))
    done = subprocess.run([sys.executable, str(matches[0]), "--json"], capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit("%s failed its self-checks; fix the model before drawing figures" % matches[0].name)
    _CACHE[prefix] = json.loads(done.stdout)
    return _CACHE[prefix]


# ----------------------------------------------------------------------------
# Figures
# ----------------------------------------------------------------------------

def fig_kinetic_vs_coupled():
    data = model("m01")
    s = data["series"]
    t = s["t"]
    width, height = 760, 394
    left = Panel(64, 138, 280, 190, (0, 20), (0, 15))
    left.heading("Position width of a free particle", legend_rows=2)
    left.y_axis(ticks=[0, 5, 10, 15])
    left.x_axis(ticks=[0, 5, 10, 15, 20], title="time")
    left.line(t, s["width_free"], SERIES[1], "Position width of particle 1 in free flight")
    left.label(20, s["width_free"][-1], "width %.1f" % s["width_free"][-1], dx=-10, dy=-10, anchor="end")

    right = Panel(432, 138, 280, 190, (0, 20), (0, 0.3))
    right.heading("Entanglement between the two particles", legend_rows=2)
    right.y_axis(ticks=[0, 0.1, 0.2, 0.3])
    right.x_axis(ticks=[0, 5, 10, 15, 20], title="time")
    right.line(t, s["entropy_coupled"], SERIES[0], "Entanglement entropy with linear coupling", end_dot=False)
    zero = [max(a, b) for a, b in zip(s["entropy_free"], s["entropy_traps"])]
    right.line(t, zero, SERIES[1], "Entanglement entropy with kinetic-only dynamics (free flight, separate traps)")
    peak = max(s["entropy_coupled"])
    peak_t = next(time for time, value in zip(t, s["entropy_coupled"]) if value > 0.98 * peak)
    right.legend([(SERIES[0], "linearly coupled: rises to %.3f and returns to 0" % peak),
                  (SERIES[1], "kinetic only (free flight, separate traps): exactly 0")], stacked=True)

    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "Motion without interaction never entangles",
                  "Two particles, Gaussian states. Left: position width. Right: entanglement entropy in nats.",
                  body,
                  "Two line charts. Left: the position width of a free particle grows from 0.7 to 14.2 over 20 time units. "
                  "Right: the entanglement entropy between two particles stays exactly zero under free flight and under "
                  "separate traps, and oscillates between 0 and %.3f nats when the particles are linearly coupled." % peak)


def fig_free_fermion_growth():
    data = model("m04")
    s, r = data["series"], data["results"]
    t, numeric, predicted = s["t"], s["renyi2"], s["renyi2_quasiparticle"]
    bound = r["entropy_bound"]
    width, height = 760, 392
    panel = Panel(64, 112, 520, 216, (0, 12), (0, 12))
    panel.y_axis(ticks=[0, 3, 6, 9, 12])
    panel.x_axis(ticks=[0, 2, 4, 6, 8, 10, 12], title="time after the quench, in units of 1/J")
    panel.reference_line(bound, "largest possible for 16 sites: %.2f" % bound, align="start")
    panel.line(t, predicted, SERIES[1], "Quasi-particle prediction")
    panel.line(t, numeric, SERIES[0], "Exact numerics")
    panel.legend([(SERIES[0], "exact calculation"), (SERIES[1], "freely moving pairs (prediction)")])
    panel.label(t[-1], numeric[-1], "%.2f" % numeric[-1], dx=10, dy=12)
    panel.label(t[-1], predicted[-1], "%.2f" % predicted[-1], dx=10, dy=-4)
    return figure(width, height,
                  "Hopping alone carries entanglement between regions",
                  "Free fermions on a ring of 96 sites, started with every other site occupied. Entanglement of a 16-site block, in nats.",
                  panel.render(),
                  "Line chart. The Renyi-2 entanglement entropy of a 16-site block rises from 0 almost linearly, at about %.2f nats "
                  "per unit time, then bends over and reaches %.2f at time 12. The prediction from freely moving entangled pairs "
                  "tracks it closely and reaches %.2f. The maximum possible is %.2f."
                  % (r["growth_rate_fitted"], numeric[-1], predicted[-1], bound))


def fig_sudden_death():
    data = model("m05")
    s, r = data["series"], data["results"]
    t = s["decay_Gt"]
    families = [("0", "decay_concurrence_a_0", "a = 0: never reaches zero"),
                ("1/3", "decay_concurrence_a_1_over_3", "a = 1/3: never reaches zero"),
                ("0.5", "decay_concurrence_a_0.5", "a = 0.5: dies at %.2f" % r["death_Gt_formula_a_0.5"]),
                ("1", "decay_concurrence_a_1", "a = 1: dies at %.2f" % r["death_Gt_formula_a_1"])]
    width, height = 760, 372
    panel = Panel(64, 92, 400, 216, (0, 3), (0, 0.7))
    panel.y_axis(ticks=[0, 0.2, 0.4, 0.6])
    panel.x_axis(ticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], title="time, in units of the decay time of one qubit")
    entries = []
    for index, (_, key, label) in enumerate(families):
        color = RAMP[index]
        pairs = [(a, b) for a, b in zip(t, s[key]) if a <= 3.0]
        xs, ys = [a for a, _ in pairs], [b for _, b in pairs]
        panel.line(xs, ys, color, label, end_dot=False)
        entries.append((color, label))
    for index, key in ((2, "death_Gt_formula_a_0.5"), (3, "death_Gt_formula_a_1")):
        panel.dot(r[key], 0, RAMP[index], "entanglement reaches exactly zero here")
    legend_svg, _ = legend(500, 118, entries, stacked=True, row_height=22)
    note = [text(500, 226, "Dots mark where entanglement", size=11.5),
            text(500, 242, "reaches exactly zero. Each qubit's", size=11.5),
            text(500, 258, "own coherence is then still %.0f%%" % (100 * r["one_qubit_coherence_at_death_a_1"]), size=11.5),
            text(500, 274, "(a = 1) of its starting value.", size=11.5)]
    body = "\n".join([panel.render(), legend_svg] + note)
    return figure(width, height,
                  "Entanglement can die at a finite time",
                  "Two qubits, each losing energy to its own surroundings. Concurrence (0 = no entanglement) for four starting states.",
                  body,
                  "Line chart of concurrence against time for four initial states labelled by a parameter a. For a = 0 and a = 1/3 "
                  "the concurrence decays smoothly and never reaches zero. For a = 0.5 it reaches exactly zero at time %.2f, and for "
                  "a = 1 at time %.2f, while each qubit's own coherence is still decaying smoothly."
                  % (r["death_Gt_formula_a_0.5"], r["death_Gt_formula_a_1"]))


def fig_dilution():
    data = model("m11")
    s, r, p = data["series"], data["results"], data["params"]
    layers, pairs, entropy = s["circuit_layer"], s["circuit_entangled_pairs"], s["circuit_mean_entropy"]
    n = p["circuit_qubits"]
    total_pairs = n * (n - 1) // 2
    peak, peak_layer = r["circuit_peak_entangled_pairs"], r["circuit_peak_layer"]
    last_entangled = max(layer for layer, count in zip(layers, pairs) if count > 0)
    ln2 = math.log(2)
    width, height = 760, 372
    left = Panel(64, 104, 280, 200, (0, 12), (0, 8))
    left.heading("Pairs entangled with each other (of %d)" % total_pairs)
    left.y_axis(ticks=[0, 2, 4, 6, 8])
    left.x_axis(ticks=[0, 2, 4, 6, 8, 10, 12], title="circuit layer")
    left.line(layers, pairs, SERIES[0], "Number of qubit pairs with a negative partial transpose")
    left.dot(peak_layer, peak, SERIES[0], "Most entangled pairs")
    left.label(peak_layer, peak, "%d pairs after layer %d" % (peak, peak_layer), dx=10, dy=-6)
    left.label(12, 0, "none after layer %d" % last_entangled, dx=-4, dy=-12, anchor="end")

    right = Panel(432, 104, 280, 200, (0, 12), (0, 0.8))
    right.heading("Entanglement of one qubit with the rest (nats)")
    right.y_axis(ticks=[0, 0.2, 0.4, 0.6, 0.8])
    right.x_axis(ticks=[0, 2, 4, 6, 8, 10, 12], title="circuit layer")
    right.reference_line(ln2, "ln 2 = %.3f, the most one qubit can share" % ln2, align="start")
    right.line(layers, entropy, SERIES[0], "Mean entanglement entropy of one qubit with the other seven")
    right.label(12, entropy[-1], "%.3f" % entropy[-1], dx=-2, dy=17, anchor="end")
    right.label(1, entropy[0], "%.3f" % entropy[0], dx=6, dy=16)
    right.dot(1, entropy[0], SERIES[0], "Mean entanglement entropy after layer 1")

    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "Interaction makes pairwise entanglement, then dilutes it into the whole",
                  "%d qubits, random two-qubit gates in a brick-wall pattern, starting from a product state." % n,
                  body,
                  "Two line charts against circuit layer, 1 to %d. Left: the number of qubit pairs that are entangled "
                  "with each other rises to %d of %d after layer %d, then falls, and is zero from layer %d on. Right: "
                  "the mean entanglement entropy of one qubit with the rest rises from %.3f to %.3f nats, close to the "
                  "maximum ln 2 = %.3f; the random-state average is %.3f."
                  % (len(layers), peak, total_pairs, peak_layer, last_entangled + 1, entropy[0], entropy[-1], ln2,
                     r["circuit_page_value"]))


def fig_squeezing_bell():
    data = model("m10")
    s, r = data["series"], data["results"]
    rs, entropy = s["r"], s["entropy"]
    bell_r, bell = s["bell_r"], s["bell_chsh_grid_max"]
    tsirelson = 2 * math.sqrt(2)
    width, height = 760, 380
    left = Panel(64, 104, 280, 200, (0, 3), (0, 6))
    left.heading("Entanglement entropy of the pair (nats)")
    left.y_axis(ticks=[0, 2, 4, 6])
    left.x_axis(ticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], title="squeezing parameter r")
    left.line(rs, entropy, SERIES[0], "Entanglement entropy of a two-mode squeezed state")
    left.label(rs[-1], entropy[-1], "%.2f at r = %g" % (entropy[-1], rs[-1]), dx=-12, dy=4, anchor="end")
    left.label(0, 4.6, "no ceiling: %.1f nats at r = 100" % r["entropy_r_100"], dx=12)

    right = Panel(432, 104, 280, 200, (0, 5), (1.0, 3.0))
    right.heading("Largest CHSH value from quadratures")
    right.y_axis(ticks=[1.0, 1.5, 2.0, 2.5, 3.0])
    right.x_axis(ticks=[0, 1, 2, 3, 4, 5], title="squeezing parameter r")
    right.reference_line(tsirelson, "2.83: quantum maximum", align="end")
    right.reference_line(2.0, "2: local bound", align="start")
    right.line(bell_r, bell, SERIES[0], "Largest CHSH value over the angle grid", end_dot=False)
    for x_value, y_value in zip(bell_r, bell):
        right.dot(x_value, y_value, SERIES[0], "r = %g: CHSH %.10f" % (x_value, y_value))
    right.label(bell_r[0], bell[0], "%.3f" % bell[0], dx=10, dy=4)
    right.label(bell_r[1], bell[1], "%.3f" % bell[1], dx=6, dy=18)
    right.label(bell_r[2], bell[2], "%.4f" % bell[2], dx=0, dy=20, anchor="middle")
    deficit_exponent = int(math.floor(math.log10(2 - bell[3])))
    right.label(bell_r[3], bell[3], "2 − %.1f × %s" % ((2 - bell[3]) / 10.0 ** deficit_exponent, decade(deficit_exponent)),
                dx=0, dy=20, anchor="end")

    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "Squeezed pairs: entanglement without limit, Bell violation never",
                  "Two-mode squeezed state made by a linear (quadratic) Hamiltonian. Right: sign-binned quadrature measurements.",
                  body,
                  "Two charts against the squeezing parameter r. Left: the entanglement entropy rises from 0, almost "
                  "linearly for r above 1, to %.2f nats at r = 3, and is %.1f nats at r = 100. Right: the largest CHSH "
                  "value reachable with quadrature measurements, computed at r = 0.5, 1, 2 and 5, is %.3f, %.3f, %.4f and "
                  "%.10f: it approaches the local bound of 2 from below and never reaches it, let alone the quantum "
                  "maximum 2.83." % (entropy[-1], r["entropy_r_100"], bell[0], bell[1], bell[2], bell[3]))


def fig_parahydrogen():
    data = model("m12")
    s, r = data["series"], data["results"]
    temps, fraction = s["para_T"], s["para_fraction"]
    marked = [(20, r["para_fraction_20K"]), (77, r["para_fraction_77K"]), (300, r["para_fraction_300K"])]
    crossing = r["para_half_temperature_K"]
    width, height = 760, 360
    panel = Panel(64, 84, 440, 216, (0, 400), (0.2, 1.0))
    panel.y_axis(ticks=[0.2, 0.4, 0.6, 0.8, 1.0])
    panel.x_axis(ticks=[0, 50, 100, 150, 200, 250, 300, 350, 400], title="temperature at which the hydrogen was equilibrated (K)")
    panel.reference_line(0.5, "1/2: entangled above this line", align="end")
    panel.line(temps, fraction, SERIES[0], "Equilibrium para fraction of hydrogen", end_dot=False)
    for temperature, value in marked:
        panel.dot(temperature, value, SERIES[0], "%g K: para fraction %.4f" % (temperature, value))
    panel.label(20, marked[0][1], "20 K: %.3f" % marked[0][1], dx=10, dy=-9)
    panel.label(77, marked[1][1], "77 K: %.3f" % marked[1][1], dx=10, dy=-8)
    panel.label(300, marked[2][1], "300 K: %.3f" % marked[2][1], dx=0, dy=-12, anchor="middle")
    note = [text(536, 112, "The two proton spins of H₂ are a", size=11.5),
            text(536, 128, "singlet-plus-noise mixture. They are", size=11.5),
            text(536, 144, "entangled when the para (singlet)", size=11.5),
            text(536, 160, "fraction is above 1/2, which", size=11.5),
            text(536, 176, "equilibrium reaches below %.0f K." % crossing, size=11.5),
            text(536, 200, "Without a catalyst the fraction", size=11.5),
            text(536, 216, "changes over days or longer, so", size=11.5),
            text(536, 232, "hydrogen made cold stays", size=11.5),
            text(536, 248, "entangled after warming.", size=11.5)]
    body = "\n".join([panel.render()] + note)
    return figure(width, height,
                  "Cold hydrogen is entangled; warm equilibrium hydrogen is not",
                  "Equilibrium para (nuclear singlet) fraction of H₂ against temperature, rigid-rotor levels.",
                  body,
                  "Line chart of the equilibrium para fraction of hydrogen against temperature from 10 to 400 K. It falls "
                  "from almost 1 at low temperature through the entanglement threshold of one half at %.1f K to 0.25 at "
                  "high temperature. Marked: %.3f at 20 K, %.3f at 77 K, %.3f at 300 K."
                  % (crossing, marked[0][1], marked[1][1], marked[2][1]))


# Lifetimes and timescales for the "timescales" figure. Every number is from the research dossiers; the comment
# on each row names the dossier key (and cluster) it comes from. Fields: group (0 calculated decoherence of charge
# superpositions in the brain, 1 measured lifetimes in warm matter and laboratory ensembles, 2 proposed by
# quantum theories of mind, 3 timescales of the brain and of experience), label, low and high in seconds (equal
# for a single value), value as printed, basis (measured, calculated or proposed).
TIMESCALE_GROUPS = [
    "Calculated: charge superpositions in the brain",
    "Measured: warm matter and laboratory ensembles",
    "Proposed by quantum theories of mind",
    "Timescales of the brain and of experience",
]
TIMESCALES = [
    # tegmark2000 (C04): Table 1, neuron with colliding ion or water 1e-20 s, nearby ion 1e-19 s
    (0, "Neuron firing state (Tegmark)", 1e-20, 1e-19, "10⁻²⁰ to 10⁻¹⁹ s", "calculated"),
    # tegmark2000 (C04): Table 1, microtubule kink of about 10^3 charges, distant ion, 1e-13 s
    (0, "Microtubule kink, 1,000 charges (Tegmark)", 1e-13, 1e-13, "10⁻¹³ s", "calculated"),
    # hagan2002 (C04): published abstract, Orch OR parameters, 10^-5 to 10^-4 s
    (0, "Microtubule, Orch OR inputs (Hagan et al.)", 1e-5, 1e-4, "10⁻⁵ to 10⁻⁴ s", "calculated"),
    # duan2017 (C05): FMO electronic coherence decays in 60 fs at 296 K
    (1, "Photosynthetic protein, electronic, 296 K", 60e-15, 60e-15, "60 fs", "measured"),
    # sprague2014 (C03; co-first author's thesis on lee2011): optical-phonon coherence time T2 = 6.9 ps of the two
    # room-temperature diamonds. This is a coherence time, not an entanglement lifetime: the entanglement was
    # verified 350 fs after creation, and brezinski2012 disputes that it is nonlocal entanglement.
    (1, "Diamond phonon coherence, 300 K", 6.9e-12, 6.9e-12, "7 ps", "measured"),
    # xu2021 (C05): radical-pair lifetime of about 100 ns in purified robin cryptochrome 4 (in vitro, mT fields);
    # the authors estimate about 1 us would be needed at Earth strength. A pair lifetime, not a coherence time.
    (1, "Cryptochrome radical-pair lifetime, in vitro", 100e-9, 100e-9, "100 ns", "measured"),
    # julsgaard2001 (C03) 0.5 ms; krauter2011 (C03) 0.04 s held by engineered dissipation ("event-ready": no photon
    # detection needed to generate it, but verified by a later probe measurement)
    (1, "Two cesium vapor cells, room temperature", 0.5e-3, 0.04, "0.5 ms to 0.04 s", "measured"),
    # wansapura1999 (C04, C27): human brain at 3 T, T2 80 and 110 ms, T1 832 and 1331 ms
    (1, "Brain water protons, 3 T: spin relaxation", 0.08, 1.331, "0.08 to 1.3 s", "measured"),
    # ren2015 (C27): human brain at 7 T, apparent 31P T1 from 1.13 s (beta-ATP) to 6.79 s (GPE)
    (1, "Brain ³¹P metabolites, 7 T: spin relaxation", 1.13, 6.79, "1.1 to 6.8 s", "measured"),
    # stevanato2015 (C04, C27): 13C singlet order, 4250 s at 0.4 T, room-temperature solution
    (1, "Nuclear singlet: spin order, not entanglement", 4250, 4250, "71 min", "measured"),
    # schmidt2019 (C27): para-ortho conversion of dissolved H2 at 300 K, 10 to 300 minutes
    (1, "Parahydrogen in solution, 300 K", 600, 18000, "10 to 300 min", "measured"),
    # hameroff2014 (C06) tau = 25 ms; hameroff1996b (C06) tau = 500 ms
    (2, "Orch OR conscious event (collapse time)", 0.025, 0.5, "25 to 500 ms", "proposed"),
    # fisher2015 (C07): 31P coherence in a Posner molecule, about 10^5 s, about one day
    (2, "Posner ³¹P spins (Fisher's estimate)", 1e5, 1e5, "10⁵ s, about a day", "proposed"),
    # player2018 (C07): upper bound of 37 min on entanglement between Posner molecules
    (2, "Posner entanglement: calculated upper bound", 37 * 60, 37 * 60, "37 min", "calculated"),
    # tegmark2000 (C04): neuron firing, 10^-4 to 10^-3 s (the dynamical timescale Tegmark uses)
    (3, "Neuron firing", 1e-4, 1e-3, "0.1 to 1 ms", "as given by Tegmark"),
    # herzog2016 (C13): temporal order judgement needs 20 to 50 ms in every modality
    (3, "Telling which of two stimuli came first", 0.020, 0.050, "20 to 50 ms", "measured"),
    # dainton2023 (C13): a stimulus takes as little as 60 ms or as long as 500 ms to reach experience
    (3, "Time for a stimulus to reach experience", 0.060, 0.500, "60 to 500 ms", "measured"),
    # dainton2023 (C13): specious present, Strawson about 300 ms to Poppel 2 to 3 s
    (3, "Specious present (estimates)", 0.3, 3.0, "0.3 to 3 s", "proposed"),
]


def fig_timescales():
    width = 760
    plot_left, plot_right = 336, 726
    low_exp, high_exp = -21, 6
    header_height, row_height = 26, 21
    top = 78
    groups = [[row for row in TIMESCALES if row[0] == index] for index in range(len(TIMESCALE_GROUPS))]
    rows_bottom = top + header_height * len(groups) + row_height * len(TIMESCALES)
    panel = Panel(plot_left, top, plot_right - plot_left, rows_bottom - top, (10.0 ** low_exp, 10.0 ** high_exp), (0, 1),
                  x_log=True)
    labelled = list(range(low_exp, high_exp + 1, 3))
    units = {-18: "as", -15: "fs", -12: "ps", -9: "ns", -6: "µs", -3: "ms", 0: "s", 3: "17 min", 6: "12 days"}
    outside = []
    y = top
    for index, rows in enumerate(groups):
        color = SERIES[index]
        key_y = y + 17
        outside.append('<line x1="24" y1="%s" x2="42" y2="%s" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                       % (fmt(key_y - 4), fmt(key_y - 4), color))
        outside.append('<circle cx="33" cy="%s" r="3.5" fill="%s" stroke="%s" stroke-width="1.5"/>'
                       % (fmt(key_y - 4), color, SURFACE))
        outside.append(text(48, key_y, TIMESCALE_GROUPS[index], size=12, fill=INK, weight="600"))
        y += header_height
        band_top, band_bottom = y, y + row_height * len(rows)
        panel.x_grid([10.0 ** e for e in labelled], top=band_top, bottom=band_bottom)
        for _, label, low, high, value, basis in rows:
            centre = y + row_height / 2
            outside.append(text(48, centre + 4, label, size=11.5, fill=INK))
            x0, x1 = panel.range_mark(low, high, centre, color, "%s: %s (%s)" % (label, value, basis))
            if x1 + 10 + text_width(value, 11) <= plot_right:
                panel.parts.append(text(x1 + 10, centre + 4, value, size=11, fill=INK_SECONDARY))
            else:
                panel.parts.append(text(x0 - 10, centre + 4, value, size=11, fill=INK_SECONDARY, anchor="end"))
            y += row_height
    base = rows_bottom + 6
    panel.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                       % (fmt(plot_left), fmt(base), fmt(plot_right), fmt(base), AXIS))
    for exponent in range(low_exp, high_exp + 1):
        x = panel.px(10.0 ** exponent)
        tick = 5 if exponent in labelled else 3
        panel.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                           % (fmt(x), fmt(base), fmt(x), fmt(base + tick), AXIS))
    for exponent in labelled:
        x = panel.px(10.0 ** exponent)
        panel.parts.append(text(x, base + 19, decade(exponent), size=11, fill=INK_MUTED, anchor="middle",
                                extra='font-variant-numeric="tabular-nums"'))
        if exponent in units:
            panel.parts.append(text(x, base + 33, units[exponent], size=10.5, fill=INK_MUTED, anchor="middle"))
    panel.parts.append(text((plot_left + plot_right) / 2, base + 53, "time in seconds (logarithmic scale)",
                            size=11, fill=INK_MUTED, anchor="middle"))
    height = int(base + 76)
    body = "\n".join(outside + [panel.render()])
    described = "; ".join("%s, %s (%s)" % (label, value, basis) for _, label, _, _, value, basis in TIMESCALES)
    return figure(width, height,
                  "How long quantum order lasts depends on what carries it",
                  "Lifetimes and timescales from 10⁻²⁰ s to a day. A dot is a single value; a line spans a range.",
                  body,
                  "Range chart on a logarithmic time axis from 10^-21 to 10^6 seconds, in four groups. " + described + ".")


FIGURES = {
    "kinetic-vs-coupled": fig_kinetic_vs_coupled,
    "free-fermion-growth": fig_free_fermion_growth,
    "sudden-death": fig_sudden_death,
    "dilution": fig_dilution,
    "squeezing-bell": fig_squeezing_bell,
    "parahydrogen": fig_parahydrogen,
    "timescales": fig_timescales,
}


def main(argv):
    args = argv[1:]
    theme = DEFAULT_THEME
    if "--theme" in args:
        at = args.index("--theme")
        if at + 1 >= len(args) or args[at + 1] not in THEMES:
            print("--theme needs one of: %s" % ", ".join(THEMES))
            return 2
        theme = args[at + 1]
        del args[at:at + 2]
    use_theme(theme)
    wanted = args
    OUT.mkdir(parents=True, exist_ok=True)
    made = 0
    for name, build in FIGURES.items():
        if wanted and not any(w in name for w in wanted):
            continue
        svg = build()
        path = OUT / (name + ".svg")
        path.write_text(svg, encoding="utf-8")
        print("wrote %s (%d bytes)" % (path.relative_to(ROOT), len(svg)))
        made += 1
    if not made:
        print("no figure matched %s; available: %s" % (wanted, ", ".join(FIGURES)))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
