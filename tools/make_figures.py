#!/usr/bin/env python3
"""Regenerate the figures in docs/assets/figures/.

Run from the repository root:

    python3 tools/make_figures.py                  # all figures, each following the reader's color scheme
    python3 tools/make_figures.py dilution         # only figures whose name contains "dilution"
    python3 tools/make_figures.py --theme dark     # the same figures on the dark surface only
    python3 tools/make_figures.py --theme light    # the same figures on the light surface only
    python3 tools/make_figures.py --out DIR        # write them somewhere else (to look before replacing)

By default each figure is one file that carries both sets of colors: it is drawn twice, dark and light, and
the two drawings (which differ only in their colors) are merged, with the colors as custom properties that a
prefers-color-scheme query switches. A figure shown through <img> evaluates that query itself, so the figures
follow the page with no script. The page's own switch can also force one scheme by adding #es-light or
#es-dark to the figure's address. A renderer that knows none of this shows the dark drawing.

There are three kinds of figure, and the difference matters for trusting them.

1. Charts drawn from a toy model. Each is built from the JSON the model prints with --json, so the picture
   cannot drift from the numbers: kinetic-vs-coupled (m01), beam-splitter (m02), free-fermion-growth (m04),
   sudden-death, regeneration and hero, with hero-narrow, the same picture drawn for phones (m05), linear-limits (m06), bell-correlations (m07), period-doubling
   (m08; its left panel is the logistic map computed here, its marked values are the model's), unfolding (m09,
   from the model's own edge lists), squeezing-bell (m10), dilution and monogamy-random (m11), parahydrogen (m12).
2. Charts drawn from values typed in below, each with a comment naming the page or the research-record key it
   comes from: timescales (TIMESCALES), pci (PCI_ROWS), correlation-ladder (WERNER_STEPS), microtubule-gap
   (MICROTUBULE_GAP) and solar-budget (SOLAR_BUDGET). If a page changes one of these numbers, change it here too.
3. Diagrams that restate a page in a picture: ladder, four-families, create-carry-dilute, gaussian-boundary,
   six-requirements, six-ways, unity-argument, argument-map, constellation, thread, strange-loop and wu-li-claims.
   Their wording is typed in below beside a comment naming the page it follows. They carry no numbers of their own.

Standard library only; the output is static SVG.

Style: one surface in each scheme (dark and light, matching the site's two color schemes),
thin 2px lines, hairline grid, a legend whenever there are two or more series, a few direct labels,
and text in ink colours (never in the series colour). Series colours are the first slots of a
palette checked for colour-vision-deficiency separation, with a separate step of the same hues for
each surface; ordered families use a single-hue ramp. In the family diagrams (ladder, four-families,
argument-map, six-ways and their kin) the four series colours stand, in order, for the four families
of answer; unity-argument uses them for status, and the pictorial diagrams use blue for links and
orange for records. Every chart but two has a data table beside it somewhere on the site, because a
static image cannot offer hover read-outs; pci has its numbers in the paragraph above it, and the
hero's arithmetic is on the page it illustrates.
"""

import json
import math
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
OUT = ROOT / "docs" / "assets" / "figures"

# Each theme is a complete set of colors. SERIES are categorical slots 1 to 4 in fixed order; RAMP is one hue
# in four steps for ordered families, running from the step that recedes into the surface (the lowest value)
# to the step that stands out most. REFERENCE draws reference lines (bounds, thresholds).
# Both themes' series pass every check of the data-viz palette validator against their own surface (contrast of
# each series with the surface at least 3:1, lightness band, chroma floor, color-vision and normal-vision separation).
THEMES = {
    "dark": {
        "SURFACE": "#1a1a19", "INK": "#f0efec", "INK_SECONDARY": "#c3c2b7", "INK_MUTED": "#8f8d86",
        "GRID": "#2c2c2a", "AXIS": "#383835", "BORDER": "#313130", "RAISED": "#232321", "ACCENT": "#e2a93f",
        "SERIES": ["#3987e5", "#d95926", "#199e70", "#c98500"],
        "RAMP": ["#184f95", "#2874d0", "#6da7ec", "#b7d3f6"],
        "REFERENCE": "#898781",
    },
    "light": {
        "SURFACE": "#fcfcfb", "INK": "#0b0b0b", "INK_SECONDARY": "#52514e", "INK_MUTED": "#6f6d68",
        "GRID": "#e1e0d9", "AXIS": "#c3c2b7", "BORDER": "#e4e3dd", "RAISED": "#f3f2ee", "ACCENT": "#b87400",
        "SERIES": ["#2a78d6", "#eb6834", "#199e70", "#c68300"],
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


TITLE_LEADING = 19


def title_lines(title, width):
    """How many lines a figure's title takes when it is wrapped to the figure's width (narrow drawings only)."""
    return len(wrap(title, 15, width - 48, bold=True))


def figure(width, height, title, subtitle, body, description, wrap_title=False):
    """Wrap panels in a complete SVG document. A narrow drawing may wrap its title; it then places its own
    subtitle and body below the title's last line, TITLE_LEADING apart (see title_lines)."""
    if wrap_title:
        heading, _ = paragraph(24, 32, title, size=15, max_width=width - 48, fill=INK, weight="600", leading=TITLE_LEADING)
    else:
        heading = text(24, 32, title, size=15, fill=INK, weight="600")
    head = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
        'aria-labelledby="fig-title fig-desc" font-family="%s">' % (width, height, width, height, FONT),
        '<title id="fig-title">%s</title>' % esc(title),
        '<desc id="fig-desc">%s</desc>' % esc(description),
        '<rect x="0.5" y="0.5" width="%d" height="%d" rx="8" fill="%s" stroke="%s"/>' % (width - 1, height - 1, SURFACE, BORDER),
        heading,
    ]
    if subtitle:
        head.append(text(24, 52, subtitle, size=12, fill=INK_SECONDARY))
    return "\n".join(head) + "\n" + body + "\n</svg>\n"



# ----------------------------------------------------------------------------
# Diagram helpers (boxes, wrapped text, arrows) for the figures that are not charts
# ----------------------------------------------------------------------------

def luminance(hex_color):
    """Relative luminance of a #rrggbb color, 0 (black) to 1 (white)."""
    channels = [int(hex_color[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def on_fill(hex_color):
    """Ink for a label set inside a colored fill: white, or near-black on a light fill."""
    return "#0b0b0b" if luminance(hex_color) > 0.42 else "#ffffff"


def wrap(content, size, max_width, bold=False):
    """Break a string into lines no wider than max_width, by the rough width estimate used for layout."""
    factor = 0.57 if bold else 0.52
    lines, current = [], ""
    for word in str(content).split():
        trial = (current + " " + word).strip()
        if current and factor * size * len(trial) > max_width:
            lines.append(current)
            current = word
        else:
            current = trial
    if current:
        lines.append(current)
    return lines


def paragraph(x, y, content, size=11.5, max_width=200.0, fill=None, weight="400", leading=None, anchor="start"):
    """Wrapped text whose first baseline is at y. Returns (svg, the baseline a following line would take)."""
    leading = leading or round(size * 1.4, 1)
    lines = wrap(content, size, max_width, bold=weight not in ("400", "500"))
    parts = [text(x, y + index * leading, part, size=size, fill=fill, anchor=anchor, weight=weight)
             for index, part in enumerate(lines)]
    return "\n".join(parts), y + len(lines) * leading


def card(x, y, width, height, fill=None, stroke=None, rx=8, stroke_width=1):
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"/>'
            % (fmt(x), fmt(y), fmt(width), fmt(height), rx, fill or RAISED, stroke or BORDER, stroke_width))


def rule(x1, y1, x2, y2, color=None, width=1, cap="butt"):
    return ('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" stroke-linecap="%s"/>'
            % (fmt(x1), fmt(y1), fmt(x2), fmt(y2), color or AXIS, width, cap))


def arrow(x1, y1, x2, y2, color=None, width=1.5, head=7.0):
    """A straight arrow from (x1, y1) to (x2, y2) with a filled head at the far end."""
    color = color or INK_MUTED
    angle = math.atan2(y2 - y1, x2 - x1)
    cos, sin = math.cos(angle), math.sin(angle)
    base_x, base_y = x2 - head * cos, y2 - head * sin
    half = head * 0.48
    points = [(x2, y2), (base_x + half * sin, base_y - half * cos), (base_x - half * sin, base_y + half * cos)]
    return (rule(x1, y1, base_x, base_y, color, width, cap="round")
            + '<polygon points="%s" fill="%s"/>' % (" ".join("%s,%s" % (fmt(a), fmt(b)) for a, b in points), color))


def badge(cx, cy, label, color, radius=12, size=12.5):
    """A filled disc with a short label inside it (a rung or a step number)."""
    return ('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (fmt(cx), fmt(cy), radius, color)
            + text(cx, cy + size * 0.36, label, size=size, fill=on_fill(color), anchor="middle", weight="700"))


def key_dot(cx, cy, color, radius=4.5):
    """The colored mark that sits beside a text label, so that text never has to wear the color."""
    return ('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.5"/>'
            % (fmt(cx), fmt(cy), radius, color, SURFACE))


def dot_legend(x, y, entries, gap=22):
    """Colored dots with labels in a row, for diagrams (charts use legend(), whose keys are line marks)."""
    parts = []
    cursor = x
    for color, label in entries:
        parts.append(key_dot(cursor + 5, y - 4, color))
        parts.append(text(cursor + 16, y, label, size=11.5, fill=INK_SECONDARY))
        cursor += 16 + text_width(label, 11.5) * 0.93 + gap
    return "\n".join(parts)


def tinted(color, opacity):
    return 'fill="%s" fill-opacity="%s"' % (color, opacity)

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
    left.x_axis(ticks=[0, 5, 10, 15, 20], title="time (model units)")
    left.line(t, s["width_free"], SERIES[1], "Position width of particle 1 in free flight")
    left.label(20, s["width_free"][-1], "width %.1f" % s["width_free"][-1], dx=-10, dy=-10, anchor="end")

    right = Panel(432, 138, 280, 190, (0, 20), (0, 0.3))
    right.heading("Entanglement between the two particles", legend_rows=2)
    right.y_axis(ticks=[0, 0.1, 0.2, 0.3])
    right.x_axis(ticks=[0, 5, 10, 15, 20], title="time (model units)")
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
                  "Free hopping spreads entanglement between regions, not between particles",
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
        color = SERIES[index]
        pairs = [(a, b) for a, b in zip(t, s[key]) if a <= 3.0]
        xs, ys = [a for a, _ in pairs], [b for _, b in pairs]
        panel.line(xs, ys, color, label, end_dot=False)
        entries.append((color, label))
    for index, key in ((2, "death_Gt_formula_a_0.5"), (3, "death_Gt_formula_a_1")):
        panel.dot(r[key], 0, SERIES[index], "entanglement reaches exactly zero here")
    legend_svg, _ = legend(500, 118, entries, stacked=True, row_height=22)
    note = [text(500, 226, "Dots mark where entanglement", size=11.5),
            text(500, 242, "reaches exactly zero. Under the same", size=11.5),
            text(500, 258, "noise one qubit prepared in a", size=11.5),
            text(500, 274, "superposition would still keep %.0f%%" % (100 * r["one_qubit_coherence_at_death_a_1"]), size=11.5),
            text(500, 290, "(a = 1) of its coherence.", size=11.5)]
    body = "\n".join([panel.render(), legend_svg] + note)
    return figure(width, height,
                  "Entanglement can die at a finite time",
                  "Two qubits, each losing energy to its own surroundings. Concurrence (0 = no entanglement) for four starting states.",
                  body,
                  "Line chart of concurrence against time for four initial states labelled by a parameter a. For a = 0 and a = 1/3 "
                  "the concurrence decays smoothly and never reaches zero. For a = 0.5 it reaches exactly zero at time %.2f, and for "
                  "a = 1 at time %.2f, while the coherence of a single qubit under the same noise is still decaying smoothly."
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
    note = [text(536, 112, "If the three triplet (ortho) states", size=11.5),
            text(536, 128, "are equally populated, the two", size=11.5),
            text(536, 144, "proton spins of H₂ are entangled", size=11.5),
            text(536, 160, "when the para (singlet) fraction is", size=11.5),
            text(536, 176, "above 1/2 (this site's inference).", size=11.5),
            text(536, 192, "Equilibrium reaches that below %.0f K." % crossing, size=11.5),
            text(536, 216, "Without a catalyst the fraction", size=11.5),
            text(536, 232, "changes over days or longer, so", size=11.5),
            text(536, 248, "hydrogen made cold would stay", size=11.5),
            text(536, 264, "above the line after warming.", size=11.5)]
    body = "\n".join([panel.render()] + note)
    return figure(width, height,
                  "On this site's reading, cold hydrogen is entangled and warm equilibrium hydrogen is not",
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
    # gao2026 (C30, checked once): one electron spin at a carbon-related defect in hexagonal boron nitride at room
    # temperature. Hahn echo 148 +- 8 ns; 38 us under 1,024 refocusing pulses (abstract, Supplementary Information and
    # the header of the Fig. 1k source data; one caption and the Fig. 1l table give 35 +- 10 us). A coherence time of
    # one spin under control pulses, not a lifetime of the Bell states the same experiment prepares.
    (1, "Boron nitride electron spin: coherence", 148e-9, 38e-6, "148 ns to 38 µs", "measured"),
    # neumann2008 (C30, checked once): entangled states of 13C nuclear spins at one nitrogen-vacancy defect in diamond;
    # "Quantum correlations ... persist on a millisecond time scale even at room temperature" (published abstract).
    # No number is given, so the mark sits at 1 ms and the value reads "milliseconds". lovett2009 disputes three of
    # the six states reported.
    (1, "Diamond nuclear spins: entanglement", 1e-3, 1e-3, "milliseconds", "measured"),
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
    (2, "Posner entanglement: critics' upper bound", 37 * 60, 37 * 60, "37 min", "calculated"),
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


# ----------------------------------------------------------------------------
# More figures drawn from the models
# ----------------------------------------------------------------------------

def fig_linear_limits():
    data = model("m06")
    s, r = data["series"], data["results"]
    starts = ["-2", "-0.5", "-0.01", "0.01", "0.5", "2"]
    width, height = 760, 664
    t = s["memory_t"]
    parts = [text(24, 96, "Memory: where six starting values end up", size=12.5, fill=INK, weight="600")]

    left = Panel(64, 142, 280, 150, (0, 20), (-2.2, 2.2))
    left.heading("Linear, with friction: one end state")
    left.y_axis(ticks=[-2, -1, 0, 1, 2])
    left.x_axis(ticks=[0, 5, 10, 15, 20], title="time (model units)")
    for start in starts:
        left.line(t, s["memory_linear_loss_start_" + start], SERIES[0], "start %s" % start, end_dot=False)
    left.dot(20, 0, SERIES[0], "every start ends at 0")
    left.label(20, 0, "every start ends at 0", dx=-10, dy=-12, anchor="end")

    right = Panel(432, 142, 280, 150, (0, 20), (-2.2, 2.2))
    right.heading("One cubic term added: two end states")
    right.y_axis(ticks=[-2, -1, 0, 1, 2])
    right.x_axis(ticks=[0, 5, 10, 15, 20], title="time (model units)")
    for start in starts:
        right.line(t, s["memory_bistable_start_" + start], SERIES[0], "start %s" % start, end_dot=False)
    right.dot(20, 1, SERIES[0], "positive starts end at +1")
    right.dot(20, -1, SERIES[0], "negative starts end at -1")
    right.label(20, 1, "+1: a stored bit", dx=-10, dy=-11, anchor="end")
    right.label(20, -1, "−1: the other value", dx=-10, dy=19, anchor="end")

    parts.append(text(24, 372, "Rhythm: two starts, forty times apart", size=12.5, fill=INK, weight="600"))
    rt = s["rhythm_t"]
    amplitude = r["vdp_limit_cycle_amplitude"]
    entries = [(SERIES[0], "start at 0.1"), (SERIES[1], "start at 4")]
    low = Panel(64, 440, 280, 150, (0, 40), (-4.4, 4.4))
    low.heading("Linear oscillator: amplitude set by the start", legend_rows=1)
    low.legend(entries)
    low.y_axis(ticks=[-4, -2, 0, 2, 4])
    low.x_axis(ticks=[0, 10, 20, 30, 40], title="time (model units)")
    low.line(rt, s["rhythm_x_harmonic_start_4"], SERIES[1], "start at 4", end_dot=False)
    low.line(rt, s["rhythm_x_harmonic_start_0.1"], SERIES[0], "start at 0.1", end_dot=False)

    vdp = Panel(432, 440, 280, 150, (0, 40), (-4.4, 4.4))
    vdp.heading("Van der Pol oscillator: a rhythm of its own", legend_rows=1)
    vdp.legend(entries)
    vdp.y_axis(ticks=[-4, -2, 0, 2, 4])
    vdp.x_axis(ticks=[0, 10, 20, 30, 40], title="time (model units)")
    vdp.reference_line(amplitude, "both settle at amplitude %.3f" % amplitude, align="end")
    vdp.line(rt, s["rhythm_x_van_der_pol_start_4"], SERIES[1], "start at 4", end_dot=False)
    vdp.line(rt, s["rhythm_x_van_der_pol_start_0.1"], SERIES[0], "start at 0.1", end_dot=False)

    body = "\n".join(parts + [left.render(), right.render(), low.render(), vdp.render()])
    return figure(width, height,
                  "What a linear system cannot do: hold one of two stable states, or sustain a rhythm of its own",
                  "Left: strictly linear. Right: the same system with one nonlinear term. Toy model m06.",
                  body,
                  "Four line charts in two rows. Top row, a state against time from six starting values between -2 and 2: "
                  "in the linear system with friction every start decays to 0; with one cubic term added the negative "
                  "starts end at -1 and the positive starts at +1. Bottom row, an oscillation against time from starts "
                  "of 0.1 and 4: the linear oscillator keeps amplitudes 0.1 and 4, forty to one; the van der Pol "
                  "oscillator settles at amplitude %.3f from both." % amplitude)


def logistic_orbit(r_low, r_high, columns, rows, x_low=0.0, x_high=1.0, transient=1500, keep=300):
    """Long-run values of x -> r x (1 - x) for evenly spaced r: for each column, the pixel rows visited
    (row 0 at x_high, the last row at x_low)."""
    cells = []
    for column in range(columns):
        r_value = r_low + (column + 0.5) / columns * (r_high - r_low)
        x = 0.5
        for _ in range(transient):
            x = r_value * x * (1.0 - x)
        seen = set()
        for _ in range(keep):
            x = r_value * x * (1.0 - x)
            if x_low <= x <= x_high:
                seen.add(int(round((x_high - x) / (x_high - x_low) * (rows - 1))))
        cells.append(sorted(seen))
    return cells


def fig_period_doubling():
    data = model("m08")
    s, r = data["series"], data["results"]
    end = r["logistic_cascade_end"]
    delta = r["feigenbaum_delta_literature"]
    width, height = 760, 440
    r_low, r_high = 2.8, 3.7
    x_low, x_high = 0.25, 1.0
    top, plot_height = 146, 220
    left = Panel(64, top, 400, plot_height, (r_low, r_high), (x_low, x_high))
    left.heading("Logistic map: the values x settles into", legend_rows=1)
    left.y_axis(ticks=[0.25, 0.5, 0.75, 1])
    left.x_axis(ticks=[2.8, 3.0, 3.2, 3.4, 3.6], title="growth parameter r")
    columns, rows = 400, plot_height + 1
    path = []
    for column, cells in enumerate(logistic_orbit(r_low, r_high, columns, rows, x_low, x_high)):
        x = 64 + column
        for row in cells:
            path.append("M%s %sh1" % (fmt(x), fmt(top + row)))
    left.parts.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.2"><title>%s</title></path>'
                      % ("".join(path), SERIES[0], "Long-run values of the logistic map"))
    x_end = left.px(end)
    left.parts.append(rule(x_end, top, x_end, top + plot_height, REFERENCE))
    left.parts.append(text(x_end - 6, top + plot_height - 9, "cascade ends at r = %.3f" % end, size=11,
                           fill=INK_SECONDARY, anchor="end"))
    # How many values the map cycles through in each stretch, set as a row above the plot.
    for r_value, label in ((2.9, "repeats every step"), (3.22, "every 2"), (3.497, "4"), (3.556, "8")):
        left.parts.append(text(left.px(r_value), top - 12, label, size=11, fill=INK_SECONDARY, anchor="middle"))
    left.parts.append(text(left.px(3.635), top - 12, "no period", size=11, fill=INK_SECONDARY, anchor="middle"))

    right = Panel(552, top, 176, plot_height, (2, 10), (4.0, 4.8))
    right.heading("Ratio of successive gaps", legend_rows=2)
    right.legend([(SERIES[0], "logistic map"), (SERIES[1], "sine map")], stacked=True)
    right.y_axis(ticks=[4.0, 4.2, 4.4, 4.6, 4.8])
    right.x_axis(ticks=[2, 4, 6, 8, 10], title="doubling number n")
    right.reference_line(delta, "Feigenbaum's δ = %.4f" % delta, align="end")
    for key, color, name in (("sine_delta", SERIES[1], "sine map"), ("logistic_delta", SERIES[0], "logistic map")):
        pairs = [(n, value) for n, value in zip(s["logistic_n"], s[key]) if value is not None]
        right.line([n for n, _ in pairs], [value for _, value in pairs], color, name)
    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "Period doubling: one number shared by different nonlinear maps",
                  "Left: the logistic map x → r x (1 − x). Right: how fast the doublings crowd together, in two maps. Toy model m08.",
                  body,
                  "Two charts. Left: the long-run values of the logistic map against its parameter r from 2.8 to 3.7. "
                  "One value below r = 3, then two, four and eight, the doublings crowding together until the cascade "
                  "ends at r = %.3f, beyond which the values fill bands. Right: the ratio of successive gaps between "
                  "doublings, for doubling numbers 2 to 10, in the logistic map and in a sine map. Both converge on "
                  "Feigenbaum's constant %.4f: the logistic map reaches %.6f and the sine map %.6f at the tenth doubling."
                  % (end, delta, r["logistic_delta_10"], r["sine_delta_10"]))


def fig_bell_correlations():
    data = model("m07")
    s, r = data["series"], data["results"]
    degrees = [math.degrees(a) for a in s["angle"]]
    width, height = 760, 404
    entries = [(SERIES[0], "entangled pair (singlet)"), (SERIES[1], "local model: shared hidden direction")]
    left = Panel(64, 148, 280, 190, (0, 180), (-1, 1))
    left.heading("Correlation of the two results", legend_rows=2)
    left.legend(entries, stacked=True)
    left.y_axis(ticks=[-1, -0.5, 0, 0.5, 1])
    left.x_axis(ticks=[0, 45, 90, 135, 180], labels=["0°", "45°", "90°", "135°", "180°"],
                title="angle between the two measurement directions")
    left.line(degrees, s["E_shared_vector"], SERIES[1], "Local model", end_dot=False)
    left.line(degrees, s["E_singlet"], SERIES[0], "Singlet", end_dot=False)
    left.label(45, s["E_singlet"][4], "%.3f" % s["E_singlet"][4], dx=8, dy=14)
    left.label(45, s["E_shared_vector"][4], "%.1f" % s["E_shared_vector"][4], dx=-8, dy=-8, anchor="end")
    left.dot(45, s["E_singlet"][4], SERIES[0], "Singlet at 45 degrees")
    left.dot(45, s["E_shared_vector"][4], SERIES[1], "Local model at 45 degrees")

    phi = [math.degrees(a) for a in s["phi"]]
    right = Panel(432, 148, 280, 190, (0, 180), (-3, 3))
    right.heading("CHSH combination S of four correlations", legend_rows=2)
    right.legend(entries, stacked=True)
    right.y_axis(ticks=[-3, -2, -1, 0, 1, 2, 3])
    right.x_axis(ticks=[0, 45, 90, 135, 180], labels=["0°", "45°", "90°", "135°", "180°"],
                 title="angle φ between neighboring settings")
    right.reference_line(2.0, "local bound: 2", align="start")
    right.reference_line(-2.0, "", align="start")
    right.line(phi, s["S_shared_vector"], SERIES[1], "Local model", end_dot=False)
    right.line(phi, s["S_singlet"], SERIES[0], "Singlet", end_dot=False)
    quantum = r["quantum_limit"]
    right.dot(45, -quantum, SERIES[0], "Singlet at 45 degrees: -%.3f" % quantum)
    right.dot(135, quantum, SERIES[0], "Singlet at 135 degrees: %.3f" % quantum)
    right.label(135, quantum, "%.3f = 2√2" % quantum, dx=11, dy=-5)
    right.label(45, -quantum, "−%.3f" % quantum, dx=10, dy=5)
    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "No local model follows the entangled pair between the angles where they agree",
                  "Two spins measured along directions an angle apart. Toy model m07.",
                  body,
                  "Two line charts against angle from 0 to 180 degrees. Left: the correlation of two spin measurements. "
                  "A local model with a shared hidden direction gives a straight line from -1 to 1; the entangled singlet "
                  "gives minus the cosine. They agree at 0, 90 and 180 degrees and differ between: at 45 degrees the "
                  "local model gives -0.5 and the singlet -0.707. Right: the CHSH combination of four such correlations. "
                  "The local model stays between -2 and 2; the singlet reaches -%.3f at 45 degrees and %.3f at 135 "
                  "degrees." % (quantum, quantum))


def fig_regeneration():
    data = model("m05")
    s, r = data["series"], data["results"]
    t, c = [], []
    for time, value in zip(s["sawtooth_t_over_death_time"], s["sawtooth_concurrence"]):
        if c and value > c[-1] + 0.3:  # a re-preparation: draw the jump upright
            t.append(time)
            c.append(c[-1])
        t.append(time)
        c.append(value)
    width, height = 760, 432
    left = Panel(64, 122, 400, 180, (0, 6), (0, 0.7))
    left.heading("Concurrence of a pair re-prepared every two lifetimes")
    left.y_axis(ticks=[0, 0.2, 0.4, 0.6])
    left.x_axis(ticks=[0, 1, 2, 3, 4, 5, 6], title="time, in units of the entanglement's lifetime")
    left.line(t, c, SERIES[0], "Concurrence of the pair", end_dot=False)
    # A strip under the plot: where the pair is entangled at all.
    strip_y = 360
    left.parts.append(text(264, strip_y + 26, "The bar marks when the pair is entangled at all: half the time.",
                           size=11, fill=INK_SECONDARY, anchor="middle"))
    for start in (0, 2, 4):
        left.parts.append('<rect x="%s" y="%s" width="%s" height="8" rx="4" fill="%s"><title>%s</title></rect>'
                          % (fmt(left.px(start) + 1), fmt(strip_y - 4), fmt(left.px(start + 1) - left.px(start) - 2),
                             SERIES[0], "entangled from %d to %d lifetimes" % (start, start + 1)))
    for start in (1, 3, 5):
        left.parts.append('<rect x="%s" y="%s" width="%s" height="8" rx="4" fill="%s"><title>%s</title></rect>'
                          % (fmt(left.px(start) + 1), fmt(strip_y - 4), fmt(left.px(start + 1) - left.px(start) - 2),
                             GRID, "no entanglement from %d to %d lifetimes" % (start, start + 1)))
    left.label(1.5, 0.0, "none", dx=0, dy=-9, anchor="middle")
    left.label(0, c[0], "re-prepared", dx=10, dy=4)

    periods, duty = s["regeneration_period_over_death_time"], s["regeneration_duty_cycle"]
    right = Panel(552, 122, 176, 180, (0.4, 25), (0, 1), x_log=True)
    right.heading("Share of time entangled")
    right.y_axis(ticks=[0, 0.25, 0.5, 0.75, 1], labels=["0", "25%", "50%", "75%", "100%"])
    right.x_axis(ticks=[0.5, 1, 2, 5, 20], labels=["½", "1", "2", "5", "20"], title="interval in lifetimes (log scale)")
    right.line(periods, duty, SERIES[0], "Share of time entangled", end_dot=False)
    for period, share in zip(periods, duty):
        right.dot(period, share, SERIES[0], "every %g lifetimes: entangled %.0f%% of the time" % (period, 100 * share))
    right.label(2, 0.5, "50%", dx=9, dy=0)
    right.label(5, 0.2, "20%", dx=8, dy=-4)
    right.label(20, 0.05, "5%", dx=-2, dy=-11, anchor="middle")
    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "If entanglement dies, only renewal keeps it: the arithmetic",
                  "A decaying pair, re-prepared perfectly at a fixed interval: bookkeeping, not a mechanism. Toy model m05.",
                  body,
                  "Two charts. Left: the concurrence of a pair of qubits against time. It starts at %.3f, falls to exactly "
                  "zero after one lifetime, stays at zero for a second lifetime, and is then re-prepared; the saw-tooth "
                  "repeats three times, so the pair is entangled half the time. Right: the share of time the pair is "
                  "entangled against the interval between re-preparations: 100 percent at half a lifetime and at one "
                  "lifetime, 50 percent at two, 20 percent at five and 5 percent at twenty." % c[0])


def fig_beam_splitter():
    data = model("m02")
    s = data["series"]
    names = {"i": "Laser light and nothing", "vi": "Two laser beams", "v": "Squeezed light and nothing",
             "ii": "One photon and nothing", "iii": "One photon in each port", "iv": "Two photons in one port"}
    rows = sorted(zip(s["case"], s["classical_input"], s["renyi2"]), key=lambda row: (not row[1], row[2]))
    width = 760
    top, row_height, bar = 104, 34, 14
    plot_left, plot_right = 268, 660
    scale = (plot_right - plot_left) / 1.0
    parts = []
    y = top
    group = None
    for case, classical, value in rows:
        if classical != group:
            group = classical
            parts.append(text(24, y + 14, "Classical light in" if classical else "Nonclassical light in",
                              size=12, fill=INK, weight="600"))
            y += 26
        centre = y + row_height / 2
        parts.append(text(40, centre + 4, names[case], size=11.5, fill=INK))
        length = max(0.0, value) * scale
        if length > 1:
            parts.append('<path d="M%s %sh%sa4 4 0 0 1 4 4v%sa4 4 0 0 1 -4 4h-%sz" fill="%s"><title>%s: %.4f nats</title></path>'
                         % (fmt(plot_left), fmt(centre - bar / 2), fmt(length - 4), fmt(bar - 8), fmt(length - 4),
                            SERIES[0], esc(names[case]), value))
            label = "%.3f" % value
        else:
            label = "0"
        parts.append(text(plot_left + length + 8, centre + 4, label, size=11.5, fill=INK_SECONDARY,
                          extra='font-variant-numeric="tabular-nums"'))
        y += row_height
    base = y + 6
    parts.append(rule(plot_left, top + 20, plot_left, base, AXIS))
    parts.append(rule(plot_left, base, plot_right, base, AXIS))
    for tick in (0, 0.25, 0.5, 0.75, 1.0):
        x = plot_left + tick * scale
        parts.append(rule(x, base, x, base + 4, AXIS))
        parts.append(text(x, base + 18, tick_label(tick), size=11, fill=INK_MUTED, anchor="middle",
                          extra='font-variant-numeric="tabular-nums"'))
    ln2 = math.log(2)
    x = plot_left + ln2 * scale
    parts.append(rule(x, top + 20, x, base, REFERENCE))
    parts.append(text(x + 6, top + 30, "ln 2: one fully shared bit", size=11, fill=INK_SECONDARY))
    parts.append(text((plot_left + plot_right) / 2, base + 38, "entanglement between the two output beams (Rényi-2 entropy, nats)",
                      size=11, fill=INK_MUTED, anchor="middle"))
    height = int(base + 62)
    return figure(width, height,
                  "A beam splitter converts nonclassical light into entanglement; it creates none",
                  "Six inputs to a 50:50 beam splitter, and the entanglement between its two outputs. Toy model m02.",
                  "\n".join(parts),
                  "Horizontal bar chart of the entanglement between the two output beams of a beam splitter for six inputs. "
                  "Classical inputs give zero: laser light with nothing in the other port, and two laser beams. "
                  "Nonclassical inputs give more: " + "; ".join(
                      "%s, %.3f nats" % (names[case].lower(), value) for case, classical, value in rows if not classical) + ".")


def fig_monogamy_random():
    data = model("m11")
    s = data["series"]
    counts = s["random_N"]
    share = [100 * value for value in s["random_entangled_fraction"]]
    entropy = s["random_mean_entropy"]
    ln2 = math.log(2)
    width, height = 760, 372
    left = Panel(64, 104, 280, 200, (2, 11), (0, 100))
    left.heading("Pairs of qubits entangled with each other")
    left.y_axis(ticks=[0, 25, 50, 75, 100], labels=["0", "25%", "50%", "75%", "100%"])
    left.x_axis(ticks=[3, 4, 5, 6, 8, 10], title="number of qubits in a random pure state")
    left.line(counts, share, SERIES[0], "Share of qubit pairs with a negative partial transpose", end_dot=False)
    for count, value in zip(counts, share):
        left.dot(count, value, SERIES[0], "%d qubits: %.1f%% of pairs" % (count, value))
    left.label(3, share[0], "all pairs", dx=10, dy=4)
    left.label(5, share[2], "%.0f%%" % share[2], dx=10, dy=-2)
    left.label(8, 0, "none", dx=0, dy=-10, anchor="middle")

    right = Panel(432, 104, 280, 200, (2, 11), (0, 0.8))
    right.heading("Entanglement of one qubit with the rest (nats)")
    right.y_axis(ticks=[0, 0.2, 0.4, 0.6, 0.8])
    right.x_axis(ticks=[3, 4, 5, 6, 8, 10], title="number of qubits in a random pure state")
    right.reference_line(ln2, "ln 2 = %.3f, the most one qubit can share" % ln2, align="start")
    right.line(counts, entropy, SERIES[0], "Mean entanglement entropy of one qubit with the rest", end_dot=False)
    for count, value in zip(counts, entropy):
        right.dot(count, value, SERIES[0], "%d qubits: %.3f nats" % (count, value))
    right.label(3, entropy[0], "%.3f" % entropy[0], dx=8, dy=16)
    right.label(10, entropy[-1], "%.3f" % entropy[-1], dx=0, dy=18, anchor="middle")
    body = "\n".join([left.render(), right.render()])
    return figure(width, height,
                  "The more parts share entanglement, the less any two of them share",
                  "Random pure states of 3 to 10 qubits, 20 states of each size. Toy model m11.",
                  body,
                  "Two charts against the number of qubits, 3 to 10. Left: the share of qubit pairs entangled with each "
                  "other falls from 100 percent for 3 qubits to %.1f percent for 4, %.0f percent for 5, under 1 percent "
                  "for 6 and none for 8 and 10. Right: the mean entanglement of one qubit with all the rest rises from "
                  "%.3f to %.3f nats, approaching the maximum ln 2 = %.3f."
                  % (share[1], share[2], entropy[0], entropy[-1], ln2))


# Perturbational complexity under three anesthetics, for the "pci" figure. Values as given on the page
# evidence/anesthesia-brain.md from sarasso2015 (C26): six volunteers per drug; awake value, value under the drug,
# and what the volunteers reported on waking. The cutoff is from casarotto2016 (C26).
PCI_ROWS = [
    ("Propofol", 0.50, 0.24, "no experience or no recall"),
    ("Xenon", 0.47, 0.17, "no experience or no recall"),
    ("Ketamine", 0.48, 0.44, "long, vivid dreams"),
]
PCI_CUTOFF = 0.31


def fig_pci():
    width = 760
    plot_left, plot_right = 148, 520
    low, high = 0.0, 0.6
    scale = (plot_right - plot_left) / (high - low)
    top, row_height = 132, 46
    awake_color, drug_color = RAMP[3], RAMP[1]
    parts = []
    legend_svg, _ = legend(plot_left, 104, [(awake_color, "awake"), (drug_color, "under the drug, unresponsive")])
    parts.append(legend_svg)
    parts.append(text(548, 104, "Reported on waking (6 of 6)", size=11.5, fill=INK_SECONDARY))
    base = top + row_height * len(PCI_ROWS) + 6
    for tick in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        x = plot_left + (tick - low) * scale
        parts.append(rule(x, top - 6, x, base, GRID))
        parts.append(rule(x, base, x, base + 4, AXIS))
        parts.append(text(x, base + 18, tick_label(tick), size=11, fill=INK_MUTED, anchor="middle",
                          extra='font-variant-numeric="tabular-nums"'))
    parts.append(rule(plot_left, base, plot_right, base, AXIS))
    x_cut = plot_left + (PCI_CUTOFF - low) * scale
    parts.append(rule(x_cut, top - 6, x_cut, base, REFERENCE))
    parts.append(text(x_cut, base + 38, "%.2f: cutoff set by a later benchmark" % PCI_CUTOFF, size=11,
                      fill=INK_SECONDARY, anchor="middle"))
    for index, (drug, awake, under, report) in enumerate(PCI_ROWS):
        y = top + index * row_height + row_height / 2
        parts.append(text(24, y + 4, drug, size=12, fill=INK, weight="600"))
        x_awake, x_under = plot_left + (awake - low) * scale, plot_left + (under - low) * scale
        parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" stroke-linecap="round">'
                     '<title>%s: %.2f awake, %.2f under the drug</title></line>'
                     % (fmt(x_under), fmt(y), fmt(x_awake), fmt(y), drug_color, drug, awake, under))
        parts.append('<circle cx="%s" cy="%s" r="5" fill="%s" stroke="%s" stroke-width="2"><title>%s awake: %.2f</title></circle>'
                     % (fmt(x_awake), fmt(y), awake_color, SURFACE, drug, awake))
        parts.append('<circle cx="%s" cy="%s" r="5" fill="%s" stroke="%s" stroke-width="2"><title>%s: %.2f</title></circle>'
                     % (fmt(x_under), fmt(y), drug_color, SURFACE, drug, under))
        parts.append(text(x_awake + 11, y - 9, "%.2f" % awake, size=11, fill=INK_SECONDARY))
        parts.append(text(x_under - 11, y - 9, "%.2f" % under, size=11, fill=INK_SECONDARY, anchor="end"))
        parts.append(text(548, y + 4, report, size=11.5, fill=INK))
    parts.append(text((plot_left + plot_right) / 2, base + 58, "perturbational complexity index (0 to 1)", size=11,
                      fill=INK_MUTED, anchor="middle"))
    height = int(base + 80)
    described = "; ".join("%s, %.2f awake and %.2f under the drug, after which all six volunteers reported %s"
                          % (drug.lower(), awake, under, report) for drug, awake, under, report in PCI_ROWS)
    return figure(width, height,
                  "The brain's echo stayed complex only where dreams were later reported",
                  "Perturbational complexity index before and under three anesthetics, six volunteers each (Sarasso et al. 2015).",
                  "\n".join(parts),
                  "Dumbbell chart of the perturbational complexity index for three anesthetics, awake and under the drug: "
                  + described + ". A later benchmark set a cutoff at %.2f." % PCI_CUTOFF)


# Thresholds for the Werner state (a singlet of weight p mixed with noise), for the "correlation-ladder" figure.
# Values as given on the page physics/entanglement.md: separable up to 1/3 and unsteerable up to 1/2 (wiseman2007, C02);
# a local model for all projective measurements up to at least 0.6875 (designolle2023; quintino2015, renner2024, C02),
# no such model above 0.6960; CHSH violated above 1/sqrt(2).
WERNER_STEPS = [
    (0.0, 1.0 / 3.0, "Separable", "A mixture of unentangled states"),
    (1.0 / 3.0, 0.5, "Entangled", "but it cannot steer"),
    (0.5, 0.6875, "Steerable", "yet a local model covers all sharp measurements"),
    (0.6960, 1.0 / math.sqrt(2.0), "Bell-nonlocal", "under sharp measurements"),
    (1.0 / math.sqrt(2.0), 1.0, "Violates CHSH", "the standard Bell test"),
]


def fig_correlation_ladder():
    width, height = 760, 392
    left, right = 40, 720
    bar_y, bar_h = 118, 28
    colors = [GRID] + RAMP
    parts = []

    def px(p, x0=left, x1=right, p0=0.0, p1=1.0):
        return x0 + (p - p0) / (p1 - p0) * (x1 - x0)

    for index, (low, high, name, note) in enumerate(WERNER_STEPS):
        x0, x1 = px(low) + 1, px(high) - 1
        parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="%s"><title>%s: singlet weight %.4f to %.4f</title></rect>'
                     % (fmt(x0), bar_y, fmt(max(1.5, x1 - x0)), bar_h, colors[index], name, low, high))
    for tick, label in ((0, "0"), (1.0 / 3.0, "1/3"), (0.5, "1/2"), (1.0, "1")):
        x = px(tick)
        parts.append(rule(x, bar_y + bar_h + 3, x, bar_y + bar_h + 8, AXIS))
        parts.append(text(x, bar_y + bar_h + 22, label, size=11, fill=INK_MUTED, anchor="middle"))
    parts.append(text(left, bar_y - 12, "singlet weight p: none of the entangled state", size=11, fill=INK_MUTED))
    parts.append(text(right, bar_y - 12, "all of it", size=11, fill=INK_MUTED, anchor="end"))
    for index in (0, 1, 2, 4):
        low, high, name, note = WERNER_STEPS[index]
        centre = (px(low) + px(high)) / 2
        label_fill = on_fill(colors[index]) if index else INK_SECONDARY
        parts.append(text(centre, bar_y + 18, name, size=11.5, fill=label_fill, anchor="middle", weight="600"))

    # The crowded stretch from 0.66 to 0.74, drawn again at twenty times the scale.
    zoom_low, zoom_high = 0.66, 0.74
    zoom_y = 252
    zoom_left, zoom_right = 250, 720
    parts.append(rule(px(zoom_low), bar_y + bar_h + 2, zoom_left, zoom_y - 6, AXIS))
    parts.append(rule(px(zoom_high), bar_y + bar_h + 2, zoom_right, zoom_y - 6, AXIS))
    for index, (low, high, name, note) in enumerate(WERNER_STEPS):
        lo, hi = max(low, zoom_low), min(high, zoom_high)
        if hi <= lo:
            continue
        x0, x1 = px(lo, zoom_left, zoom_right, zoom_low, zoom_high) + 1, px(hi, zoom_left, zoom_right, zoom_low, zoom_high) - 1
        parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="%s"><title>%s</title></rect>'
                     % (fmt(x0), zoom_y, fmt(x1 - x0), bar_h, colors[index], name))
    for tick, label in ((0.6875, "0.6875"), (0.6960, "0.6960"), (1.0 / math.sqrt(2.0), "1/√2 = 0.7071")):
        x = px(tick, zoom_left, zoom_right, zoom_low, zoom_high)
        parts.append(rule(x, zoom_y + bar_h + 3, x, zoom_y + bar_h + 8, AXIS))
    xa = px(0.6875, zoom_left, zoom_right, zoom_low, zoom_high)
    xb = px(0.6960, zoom_left, zoom_right, zoom_low, zoom_high)
    xc = px(1.0 / math.sqrt(2.0), zoom_left, zoom_right, zoom_low, zoom_high)
    parts.append(text(xa - 4, zoom_y + bar_h + 22, "0.6875", size=11, fill=INK_MUTED, anchor="end"))
    parts.append(text(xb + 2, zoom_y + bar_h + 22, "0.6960", size=11, fill=INK_MUTED, anchor="start"))
    parts.append(text(xc + 6, zoom_y + bar_h + 22, "1/√2 = 0.7071", size=11, fill=INK_MUTED, anchor="start"))
    parts.append(text((zoom_left + xa) / 2, zoom_y + 18, "Steerable", size=11.5, fill=on_fill(colors[2]), anchor="middle", weight="600"))
    parts.append(text((xc + zoom_right) / 2, zoom_y + 18, "Violates CHSH", size=11.5, fill=on_fill(colors[4]), anchor="middle", weight="600"))
    block, _ = paragraph(zoom_left - 14, zoom_y + 12, "The stretch from 0.66 to 0.74, enlarged", size=11, max_width=150,
                         fill=INK_MUTED, anchor="end")
    parts.append(block)
    # Leaders for the two narrow parts.
    parts.append(rule((xa + xb) / 2, zoom_y + bar_h + 28, (xa + xb) / 2, zoom_y + bar_h + 46, AXIS))
    block, _ = paragraph((xa + xb) / 2, zoom_y + bar_h + 60, "The threshold for Bell nonlocality lies somewhere in this gap",
                         size=11, max_width=200, fill=INK_SECONDARY, anchor="middle")
    parts.append(block)
    parts.append(rule((xb + xc) / 2, zoom_y - 3, (xb + xc) / 2, zoom_y - 30, AXIS))
    block, _ = paragraph((xb + xc) / 2 + 7, zoom_y - 24, "Bell-nonlocal without violating CHSH", size=11, max_width=130,
                         fill=INK_SECONDARY)
    parts.append(block)
    return figure(width, height,
                  "Entangled, steerable and Bell-nonlocal are three different claims",
                  "What a singlet mixed with noise (a Werner state) can do, by the weight p of the singlet in the mixture.",
                  "\n".join(parts),
                  "A band from p = 0 to p = 1 divided into five parts, with the stretch from 0.66 to 0.74 enlarged beneath it. "
                  "Up to one third the state is separable. From one third to one half it is entangled but cannot steer. "
                  "From one half to at least 0.6875 it steers, yet a local model covers all projective measurements. "
                  "The threshold for Bell nonlocality lies between 0.6875 and 0.6960. Above it the state is Bell-nonlocal, "
                  "and above 1 over root 2, about 0.7071, it violates the CHSH inequality.")



# ----------------------------------------------------------------------------
# Diagrams: the site's argument drawn, not computed
# ----------------------------------------------------------------------------
#
# These figures restate what the pages say; the wording of each is taken from the page named in its comment, and
# a change to that page should be matched here. The four hues stand for the four families of answer throughout:
# SERIES[0] the kinetic, linear regime; SERIES[1] classical nonlinear organization; SERIES[2] quantum states
# with no classical model; SERIES[3] views beyond physical mechanism.

# From question/regimes.md: "The ladder at a glance" and "Which theories need which rung".
# Fields: rung, name, what it adds, examples, family (index into SERIES), the theories whose essential ingredient
# can first exist at this rung, on this site's reading.
LADDER = [
    (6, "Beyond physical mechanism", "Non-physical causes or principles",
     "Patterns from outside physics; a force of consciousness", 3,
     "Non-physicalist views that add to the dynamics"),
    (5, "Beyond unitary quantum mechanics", "Objective collapse",
     "Collapse models; Orch OR", 2, "Orch OR; consciousness-collapse models"),
    (4, "Non-classical quantum", "Bell-nonlocal correlations, contextuality, quantum computational advantage",
     "Loophole-free Bell experiments; quantum computers", 2, "Fisher's nuclear spins"),
    (3, "Nonlinear, closed-loop, driven", "Feedback, attractors, rhythms, self-organized patterns",
     "Living cells; brains as neuroscience models them", 1, "Global workspace, in its brain model"),
    (2, "Nonlinear, open-loop", "Thresholds, collisions, logic gates in a chain",
     "A row of dominoes; the billiard-ball computer", 1,
     "Global workspace and recurrent processing, on their computational readings"),
    (1, "Linear coupling", "Interaction whose effects add",
     "Masses on springs; ripples crossing on a pond", 0,
     "Integrated information and recurrent processing, if the coupling forms loops"),
    (0, "Free motion", "Nothing interacts",
     "Gas molecules between collisions; photons in empty space", 0, "No theory reviewed"),
]
LADDER_LINES = {
    # drawn above the rung given as key
    1: "The classical line is nonlinearity. Only above it can a system with finitely many variables compute "
       "exclusive-or, hold one of two stable states or keep a rhythm of its own.",
    3: "The quantum line is a non-Gaussian ingredient. Entanglement made below it, from Gaussian states and measured "
       "in position and momentum, has an exact classical model.",
}
FAMILY_NAMES = ["linear regime", "classical organization", "quantum, beyond a classical model", "beyond mechanism"]


def family_legend(x, y):
    return dot_legend(x, y, [(SERIES[index], name) for index, name in enumerate(FAMILY_NAMES)])


def fig_ladder():
    width = 760
    col_name, col_example, col_theory = 68, 340, 542
    parts = [family_legend(24, 86)]
    y = 114
    for label, x in (("Rung, and what it adds", col_name), ("Examples", col_example),
                     ("Theories that need at least this rung", col_theory)):
        parts.append(text(x, y, label, size=11, fill=INK_MUTED))
    y += 12
    box_top = None
    for rung, name, adds, examples, family, theories in LADDER:
        if rung == 1:
            box_top = y
        parts.append(rule(24, y, 736, y, GRID))
        parts.append(badge(40, y + 26, str(rung), SERIES[family], radius=13, size=13))
        parts.append(text(col_name, y + 23, name, size=12.5, fill=INK, weight="600"))
        block_a, bottom_a = paragraph(col_name, y + 40, adds, size=11.5, max_width=254, fill=INK_SECONDARY)
        block_b, bottom_b = paragraph(col_example, y + 23, examples, size=11.5, max_width=186, fill=INK_SECONDARY)
        block_c, bottom_c = paragraph(col_theory, y + 23, theories, size=11.5, max_width=192,
                                      fill=INK if rung else INK_MUTED)
        parts += [block_a, block_b, block_c]
        y = max(y + 54, max(bottom_a, bottom_b, bottom_c) - 16 + 13)
        if rung in (2, 4):  # a dividing line sits under rungs 2 and 4
            parts.append(rule(24, y, 736, y, REFERENCE, 2))
            block, bottom = paragraph(40, y + 20, LADDER_LINES[rung - 1], size=11, max_width=680, fill=INK_SECONDARY)
            parts.append(block)
            y = bottom - 15 + 12
    box_bottom = y
    # The seed question's own regime: rungs 0 and 1, boxed.
    parts.insert(1, '<rect x="16" y="%s" width="728" height="%s" rx="8" %s stroke="%s" stroke-opacity="0.55"/>'
                 % (fmt(box_top + 5), fmt(box_bottom - box_top - 2), tinted(SERIES[0], 0.07), SERIES[0]))
    block, bottom = paragraph(24, box_bottom + 26,
                              "Boxed: what “kinetic and linear only” covers. Read strictly it is rung 0; read broadly it adds "
                              "rung 1. The seed question asks whether these two rungs can do what rung 4 is thought to. "
                              "The right-hand column is this site's reading.",
                              size=11.5, max_width=700, fill=INK_SECONDARY)
    parts.append(block)
    height = int(bottom + 6)
    return figure(width, height,
                  "A ladder of dynamical regimes",
                  "Each rung adds one ingredient to those below it.",
                  "\n".join(parts),
                  "A ladder of seven rungs, drawn from the top down. "
                  + " ".join("Rung %d, %s: adds %s; lowest rung for: %s." % (rung, name.lower(), adds.lower(), theories)
                             for rung, name, adds, examples, family, theories in LADDER)
                  + " A line between rungs 1 and 2 marks nonlinearity, the classical dividing line. A line between rungs 3 "
                    "and 4 marks the quantum dividing line, a non-Gaussian ingredient. Rungs 0 and 1 are boxed as what "
                    "kinetic and linear only covers.")


# From question/answers.md: "Four families, five theses" and the sections on each family.
FAMILIES = [
    ("Kinetic, linear mechanism", "nothing",
     "Read strictly, nothing interacts, so nothing arises. Read loosely, collisions are already nonlinear and it "
     "merges into family 2."),
    ("Classical organization", "nonlinear, recurrent organization",
     "The mainstream bet in neuroscience. It splits over whether the right computation is enough or the material matters."),
    ("Quantum entanglement", "states of the whole that are not built from states of the parts",
     "As a requirement: a claim about substrate, sameness of computation, or speed. As enough by itself: experience "
     "wherever there is entanglement."),
    ("Beyond mechanism", "something outside physical dynamics",
     "Divides by what it adds to the dynamics: a force, a bias on outcomes, a collapse law, a principle, a pattern, "
     "or nothing."),
]


def fig_four_families():
    width = 760
    card_width, gap, rise = 169, 12, 30
    base_top = 186
    card_height = 232
    parts = []
    for index, (name, adds, note) in enumerate(FAMILIES):
        x = 24 + index * (card_width + gap)
        y = base_top - index * rise
        parts.append(card(x, y, card_width, card_height + index * rise))
        parts.append('<rect x="%s" y="%s" width="%s" height="4" rx="2" fill="%s"/>' % (fmt(x + 14), fmt(y + 12), fmt(card_width - 28), SERIES[index]))
        parts.append(badge(x + 26, y + 42, str(index + 1), SERIES[index], radius=12, size=12.5))
        block, bottom = paragraph(x + 46, y + 39, name, size=12.5, max_width=card_width - 58, fill=INK, weight="600", leading=16)
        parts.append(block)
        top = max(bottom, y + 62) + 10
        parts.append(text(x + 14, top, "Adds to matter in motion", size=10.5, fill=INK_MUTED))
        block, bottom = paragraph(x + 14, top + 16, adds, size=11.5, max_width=card_width - 28, fill=INK)
        parts.append(block)
        parts.append(rule(x + 14, bottom - 2, x + card_width - 14, bottom - 2, GRID))
        block, bottom = paragraph(x + 14, bottom + 16, note, size=11, max_width=card_width - 26, fill=INK_SECONDARY, leading=15.2)
        parts.append(block)
    # The test each step must pass against the one below it.
    for index in range(1, 4):
        x = 24 + index * (card_width + gap)
        y = base_top - index * rise  # the top of the higher step
        parts.append(arrow(x - 44, y + rise - 8, x - 16, y + 4, INK_MUTED, 1.5, 6))
    floor = base_top + card_height
    parts.append(arrow(24, floor + 26, 736, floor + 26, INK_MUTED, 1.5))
    parts.append(text(24, floor + 46, "more is added to matter in motion", size=11, fill=INK_MUTED))
    block, bottom = paragraph(736, floor + 46, "The idle-wheel test, at each step up: if the step below already explains what a "
                              "system does, the added ingredient must predict something new or explain experience itself.",
                              size=11, max_width=440, fill=INK_SECONDARY, anchor="end")
    parts.append(block)
    height = int(bottom + 8)
    return figure(width, height,
                  "Four families of answer, by what each adds",
                  "Each step up adds an ingredient, and has to earn it against the step below.",
                  "\n".join(parts),
                  "Four cards rising like steps from left to right. "
                  + " ".join("Family %d, %s: adds %s. %s" % (index + 1, name.lower(), adds, note)
                             for index, (name, adds, note) in enumerate(FAMILIES))
                  + " An arrow at each step marks the idle-wheel test: if the step below already explains what a system does, "
                    "the added ingredient must predict something new or explain experience itself.")


def fig_create_carry_dilute():
    """From physics/create-carry-dilute.md: the page's three verbs, one panel each."""
    width, height = 760, 372
    panel_width, panel_height, top = 224, 150, 96
    link = SERIES[0]
    parts = []
    captions = [
        ("1  An interaction creates", "A term in the dynamics couples two systems, and entanglement between them appears."),
        ("2  Free motion carries", "The parts fly apart. The entanglement between them stays exactly what it was."),
        ("3  The surroundings dilute", "Each part couples to what is around it, and the pair's entanglement spreads into the crowd."),
    ]

    def body(cx, cy, label):
        return ('<circle cx="%s" cy="%s" r="15" fill="%s" stroke="%s" stroke-width="1.5"/>' % (fmt(cx), fmt(cy), SURFACE, INK_SECONDARY)
                + text(cx, cy + 4.5, label, size=12.5, fill=INK, anchor="middle", weight="600"))

    def lens(x1, x2, cy, bulge, width_px, opacity):
        mid = (x1 + x2) / 2
        return ('<path d="M%s %sQ%s %s %s %sQ%s %s %s %s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%s" stroke-linecap="round"/>'
                % (fmt(x1), fmt(cy), fmt(mid), fmt(cy - bulge), fmt(x2), fmt(cy), fmt(mid), fmt(cy + bulge), fmt(x1), fmt(cy),
                   link, width_px, opacity))

    for index, (heading, caption) in enumerate(captions):
        x = 24 + index * (panel_width + 20)
        cy = top + panel_height / 2
        parts.append(card(x, top, panel_width, panel_height))
        if index == 0:
            ax, bx = x + 78, x + 146
            # the coupling: a spring between the two
            zig = "M%s %s" % (fmt(ax + 15), fmt(cy)) + "".join("l4.75 %s" % ("-7" if k % 2 == 0 else "7") if k in (0, 7) else "l4.75 %s" % ("14" if k % 2 else "-14") for k in range(8))
            parts.append(lens(ax, bx, cy, 44, 2, 1))
            parts.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.5" stroke-linejoin="round"/>' % (zig, INK_MUTED))
            parts.append(body(ax, cy, "A"))
            parts.append(body(bx, cy, "B"))
            parts.append(text(x + panel_width / 2, top + 22, "coupling", size=11, fill=INK_MUTED, anchor="middle"))
            parts.append(text(x + panel_width / 2, top + panel_height - 12, "entanglement between A and B", size=11, fill=INK_SECONDARY, anchor="middle"))
        elif index == 1:
            ax, bx = x + 40, x + panel_width - 40
            parts.append(lens(ax, bx, cy, 30, 2, 1))
            parts.append(body(ax, cy, "A"))
            parts.append(body(bx, cy, "B"))
            parts.append(arrow(ax + 30, cy - 34, ax - 4, cy - 34, INK_MUTED, 1.5, 6))
            parts.append(arrow(bx - 30, cy - 34, bx + 4, cy - 34, INK_MUTED, 1.5, 6))
            parts.append(text(x + panel_width / 2, top + panel_height - 12, "unchanged, however far they go", size=11, fill=INK_SECONDARY, anchor="middle"))
        else:
            ax, bx = x + 62, x + panel_width - 62
            parts.append(lens(ax, bx, cy, 26, 1.2, 0.45))
            for centre, side in ((ax, -1), (bx, 1)):
                for k in range(7):
                    angle = math.radians(90 + side * (-150 + k * 50))
                    radius = 44 if k % 2 == 0 else 34
                    ex, ey = centre + radius * math.cos(angle) * 1.0, cy - radius * math.sin(angle) * 0.92
                    parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1" stroke-opacity="0.75"/>'
                                 % (fmt(centre), fmt(cy), fmt(ex), fmt(ey), link))
                    parts.append('<circle cx="%s" cy="%s" r="3.5" fill="%s"/>' % (fmt(ex), fmt(ey), INK_MUTED))
            parts.append(body(ax, cy, "A"))
            parts.append(body(bx, cy, "B"))
            parts.append(text(x + panel_width / 2, top + panel_height - 12, "shared with many, thin for each", size=11, fill=INK_SECONDARY, anchor="middle"))
        parts.append(text(x, top + panel_height + 26, heading, size=12.5, fill=INK, weight="600"))
        block, _ = paragraph(x, top + panel_height + 45, caption, size=11.5, max_width=panel_width - 4, fill=INK_SECONDARY)
        parts.append(block)
        if index < 2:
            parts.append(arrow(x + panel_width + 3, cy, x + panel_width + 17, cy, INK_MUTED, 1.5, 6))
    return figure(width, height,
                  "Interactions create, kinetics carries, environments dilute",
                  "The life of one piece of entanglement, in three steps.",
                  "\n".join(parts),
                  "Three panels. First, two systems A and B joined by a coupling, with a link of entanglement between them: an "
                  "interaction creates entanglement. Second, A and B far apart and moving away, the link unchanged: free motion "
                  "carries it. Third, A and B each surrounded by many small bodies, with links from each to its surroundings and "
                  "only a faint link left between them: the surroundings dilute it.")


def fig_gaussian_boundary():
    """From physics/linear-equivalence.md: what the classical reconstruction reproduces, what it does not, and the routes out."""
    width = 760
    top, card_height = 92, 214
    inside = ["entanglement, in any amount", "the original Einstein-Podolsky-Rosen correlations",
              "teleportation, dense coding, key distribution", "no-cloning"]
    outside = ["violation of a Bell inequality", "contextuality", "exponential computational speed-up",
               "interference, and quantized energy"]
    parts = []

    def column(x, w, color, heading, premise, lead, items):
        out = [card(x, top, w, card_height),
               '<rect x="%s" y="%s" width="4" height="%s" rx="2" fill="%s"/>' % (fmt(x + 14), fmt(top + 16), 34, color),
               text(x + 28, top + 30, heading, size=13, fill=INK, weight="600")]
        block, bottom = paragraph(x + 28, top + 47, premise, size=11, max_width=w - 44, fill=INK_SECONDARY)
        out.append(block)
        out.append(text(x + 16, bottom + 12, lead, size=11, fill=INK_MUTED))
        y = bottom + 34
        for item in items:
            out.append(key_dot(x + 22, y - 4, color, 3.5))
            block, y = paragraph(x + 34, y, item, size=11.5, max_width=w - 50, fill=INK)
            out.append(block)
            y += 5
        return "\n".join(out)

    parts.append(column(24, 322, SERIES[0], "Inside the Gaussian regime",
                        "Gaussian states, energies at most quadratic, measurements of position and momentum",
                        "A classical ensemble with a limit on knowledge reproduces:", inside))
    parts.append(column(414, 322, SERIES[2], "Outside it",
                        "At least one non-Gaussian state, measurement or interaction",
                        "That classical model does not give:", outside))
    parts.append(arrow(350, top + card_height / 2, 410, top + card_height / 2, INK_MUTED, 1.5, 7))
    y = top + card_height + 34
    parts.append(text(24, y, "Three ways across, each a non-Gaussian ingredient (necessary, not sufficient)", size=12, fill=INK, weight="600"))
    routes = [("A higher-order interaction", "an energy term of third order or more"),
              ("A non-Gaussian source", "single photons fed into linear optics"),
              ("A non-Gaussian measurement", "counting photons, or their parity")]
    for index, (name, note) in enumerate(routes):
        x = 24 + index * 240
        parts.append(card(x, y + 14, 232, 58))
        parts.append(text(x + 14, y + 37, name, size=12, fill=INK, weight="600"))
        parts.append(text(x + 14, y + 56, note, size=11, fill=INK_SECONDARY))
    height = int(y + 92)
    return figure(width, height,
                  "Where entanglement has a classical model, and where it does not",
                  "Linear dynamics makes entanglement on the left. What is distinctive about entanglement lies on the right.",
                  "\n".join(parts),
                  "Two columns and a row beneath. Left, inside the Gaussian regime (Gaussian states, energies at most quadratic, "
                  "position and momentum measurements), a classical ensemble with a limit on knowledge reproduces: "
                  + "; ".join(inside) + ". Right, outside it, that model does not give: " + "; ".join(outside)
                  + ". Beneath, three ways across, each a non-Gaussian ingredient: "
                  + "; ".join("%s (%s)" % (name.lower(), note) for name, note in routes) + ".")


# From synthesis/ephemeral-sentience.md: "Six requirements" and "Assessment". Level 1 means met somewhere outside
# neural tissue or possible in principle; level 0 means proposed only. No requirement is at level 2 (shown in neural tissue).
REQUIREMENTS = [
    ("E1", "Creation", "An interaction that makes the entanglement, at a known rate", 1,
     "Met in chemistry by radical pairs; no entangling step observed in neural tissue"),
    ("E2", "Protection", "It lasts long enough to matter, or is remade often enough", 1,
     "Possible in principle only for nuclear spins prepared far from equilibrium"),
    ("E3", "Scale", "It spans enough of the system to account for unity", 0,
     "Proposals only; nerve impulses are classical signals, so it would need quantum carriers"),
    ("E4", "Coupling", "A physical path from the entangled parts to neuronal firing", 0,
     "Proposed for several candidates, shown for none"),
    ("E5", "Specificity", "It differs between conscious and unconscious states", 0,
     "The leads are behavioral, unreplicated or mixed in sign"),
    ("E6", "Individuation", "Something marks which entangled system is one subject", 0,
     "Answered only by postulate; no evidence"),
]


def level_mark(cx, cy, level, color):
    """A disc that is empty, half filled or filled: how far a requirement is met."""
    ring = '<circle cx="%s" cy="%s" r="6.5" fill="%s" stroke="%s" stroke-width="1.5"/>' % (fmt(cx), fmt(cy), SURFACE, color)
    if level == 1:
        ring += '<path d="M%s %sa6.5 6.5 0 0 0 0 13z" fill="%s"/>' % (fmt(cx), fmt(cy - 6.5), color)
    elif level == 2:
        ring += '<circle cx="%s" cy="%s" r="6.5" fill="%s"/>' % (fmt(cx), fmt(cy), color)
    return ring


def fig_six_requirements():
    width = 760
    col_demand, col_mark, col_status = 168, 410, 432
    top, row_height = 132, 50
    color = SERIES[2]
    parts = []
    x = 24
    for level, label in ((2, "shown in neural tissue: none so far"), (1, "met elsewhere, or possible in principle"), (0, "proposed only")):
        parts.append(level_mark(x + 7, 84, level, color))
        parts.append(text(x + 20, 88, label, size=11.5, fill=INK_SECONDARY))
        x += 20 + text_width(label, 11.5) + 26
    for label, x in (("Requirement", 24), ("What it demands", col_demand), ("Where the evidence stands", col_mark - 8)):
        parts.append(text(x, top - 12, label, size=11, fill=INK_MUTED))
    centres = {}
    y = top
    for code, name, demand, level, status in REQUIREMENTS:
        parts.append(rule(24, y, 664, y, GRID))
        parts.append(text(24, y + 22, code, size=12.5, fill=INK_MUTED, weight="600"))
        parts.append(text(52, y + 22, name, size=12.5, fill=INK, weight="600"))
        block_a, bottom_a = paragraph(col_demand, y + 21, demand, size=11.5, max_width=222, fill=INK_SECONDARY)
        block_b, bottom_b = paragraph(col_status, y + 21, status, size=11.5, max_width=228, fill=INK)
        parts += [block_a, block_b, level_mark(col_mark, y + 18, level, color)]
        row_bottom = max(y + row_height, max(bottom_a, bottom_b) - 16 + 12)
        centres[code] = (y + row_bottom) / 2
        y = row_bottom
    bottom = y
    # The tension between protection and coupling.
    y2, y4 = centres["E2"], centres["E4"]
    parts.append('<path d="M672 %sh10v%sh-10" fill="none" stroke="%s" stroke-width="1.5"/>' % (fmt(y2), fmt(y4 - y2), INK_MUTED))
    parts.append(text(690, (y2 + y4) / 2 - 3, "in", size=11, fill=INK_SECONDARY))
    parts.append(text(690, (y2 + y4) / 2 + 12, "tension", size=11, fill=INK_SECONDARY))
    block, bottom = paragraph(24, bottom + 24, SIX_REQUIREMENTS_NOTE, size=11.5, max_width=640, fill=INK_SECONDARY)
    parts.append(block)
    height = int(bottom + 4)
    return figure(width, height, SIX_REQUIREMENTS_TITLE,
                  "What a version of the ephemeral sentience hypothesis would have to show.",
                  "\n".join(parts), six_requirements_description())


SIX_REQUIREMENTS_TITLE = "Six requirements, and how far any candidate gets"
SIX_REQUIREMENTS_NOTE = ("E2 and E4 pull against each other: the isolation that protects entanglement also cuts it off "
                         "from the neurons it would have to act on.")


def fig_six_requirements_narrow():
    """The six requirements stacked one card each, for a phone, where the wide table would have to scroll. The
    bracket that joins E2 and E4 in the wide drawing becomes a line in each of their cards."""
    width, left, full = 380, 16, 348
    color = SERIES[2]
    parts = []
    below = 52 + TITLE_LEADING * (title_lines(SIX_REQUIREMENTS_TITLE, width) - 1)
    block, y = paragraph(24, below, "What a version of the ephemeral sentience hypothesis would have to show.", size=12,
                         max_width=332, fill=INK_SECONDARY)
    parts.append(block)
    y += 8
    for level, label in ((2, "shown in neural tissue: none so far"), (1, "met elsewhere, or possible in principle"), (0, "proposed only")):
        parts.append(level_mark(31, y - 4, level, color))
        parts.append(text(44, y, label, size=11.5, fill=INK_SECONDARY))
        y += 20
    y += 4
    tension = {"E2": "In tension with E4", "E4": "In tension with E2"}
    for code, name, demand, level, status in REQUIREMENTS:
        inner = []
        inner.append(text(left + 16, y + 26, code, size=12.5, fill=INK_MUTED, weight="600"))
        inner.append(text(left + 46, y + 26, name, size=12.5, fill=INK, weight="600"))
        inner.append(level_mark(left + full - 22, y + 22, level, color))
        inner.append(text(left + 16, y + 48, "What it demands", size=10.5, fill=INK_MUTED))
        block, bottom = paragraph(left + 16, y + 64, demand, size=11.5, max_width=full - 32, fill=INK_SECONDARY)
        inner.append(block)
        inner.append(text(left + 16, bottom + 6, "Where the evidence stands", size=10.5, fill=INK_MUTED))
        block, bottom = paragraph(left + 16, bottom + 22, status, size=11.5, max_width=full - 32, fill=INK)
        inner.append(block)
        if code in tension:
            inner.append(text(left + 16, bottom + 6, tension[code], size=11, fill=INK_SECONDARY, weight="600"))
            bottom += 16
        h = bottom - y + 2
        parts.append(card(left, y, full, h))
        parts += inner
        y += h + 10
    block, bottom = paragraph(24, y + 14, SIX_REQUIREMENTS_NOTE, size=11.5, max_width=332, fill=INK_SECONDARY)
    parts.append(block)
    height = int(bottom + 6)
    return figure(width, height, SIX_REQUIREMENTS_TITLE, None, "\n".join(parts), six_requirements_description(),
                  wrap_title=True)


def six_requirements_description():
    return ("A table of six requirements with a mark for how far each is met. "
            + " ".join("%s, %s: %s. %s (%s)." % (code, name.lower(), demand, status,
                                                "met elsewhere or possible in principle" if level else "proposed only")
                       for code, name, demand, level, status in REQUIREMENTS)
            + " None is shown in neural tissue. A bracket joins E2 and E4: isolation protects entanglement and "
              "disconnects it from neurons.")


# From beyond/index.md ("Six ways consciousness could be fundamental") and question/answers.md, in order of how
# much each adds to the dynamics: the first three change physics, the last two add no local dynamics, and
# non-physical form sits between.
SIX_WAYS = [
    ("Interaction", "A new force or field that pushes on matter",
     "Precision tests and searches for new forces"),
    ("Outcome selection", "A bias on which quantum outcome occurs",
     "It would allow signaling through entanglement; the best direct tests are null"),
    ("Collapse law", "A change to the basic quantum equation",
     "Experiments on collapse models; this version untested"),
    ("Non-physical form", "Not specified: patterns said to inform physical events",
     "Its own criterion: input that conventional accounts miss"),
    ("Teleological principle", "A law about whole histories, with no new local force",
     "Must agree with known local physics; rivals a selection effect"),
    ("Intrinsic nature", "Nothing: experience is what matter is in itself",
     "Nothing from physics, which is why it predicts little"),
]


def fig_six_ways():
    width = 760
    card_width, gap, top = 112, 8, 168
    color = SERIES[3]
    parts = []
    # A wedge: how much each view adds to physics, most on the left.
    parts.append('<path d="M24 104L736 115L24 126z" fill="%s"/>' % color)
    parts.append(text(24, 94, "adds a term to the dynamics: physics can test it", size=11, fill=INK_SECONDARY))
    parts.append(text(736, 94, "adds nothing: physics is silent", size=11, fill=INK_SECONDARY, anchor="end"))
    groups = [(0, 2, "change physics, and must answer to it"), (3, 3, "in between"), (4, 5, "add no local dynamics")]
    for first, last, label in groups:
        x0 = 24 + first * (card_width + gap)
        x1 = 24 + last * (card_width + gap) + card_width
        parts.append('<path d="M%s %sv-5h%sv5" fill="none" stroke="%s" stroke-width="1"/>' % (fmt(x0), top - 6, fmt(x1 - x0), AXIS))
        parts.append(text((x0 + x1) / 2, top - 17, label, size=10.5, fill=INK_MUTED, anchor="middle"))
    blocks, lowest = [], 0
    for index, (name, adds, limit) in enumerate(SIX_WAYS):
        x = 24 + index * (card_width + gap)
        block, bottom = paragraph(x + 10, top + 22, name, size=12, max_width=card_width - 16, fill=INK, weight="600", leading=15)
        blocks.append(block)
        y = top + 62
        blocks.append(text(x + 10, y, "Adds", size=10.5, fill=INK_MUTED))
        block, bottom = paragraph(x + 10, y + 15, adds, size=11, max_width=card_width - 18, fill=INK, leading=14.5)
        blocks.append(block)
        y = max(bottom, top + 136) + 8
        blocks.append(text(x + 10, y, "Constrained by", size=10.5, fill=INK_MUTED))
        block, bottom = paragraph(x + 10, y + 15, limit, size=11, max_width=card_width - 18, fill=INK_SECONDARY, leading=14.5)
        blocks.append(block)
        lowest = max(lowest, bottom)
    card_height = lowest - 14.5 + 14 - top
    for index in range(len(SIX_WAYS)):
        parts.append(card(24 + index * (card_width + gap), top, card_width, card_height))
    parts += blocks
    height = int(top + card_height + 24)
    return figure(width, height,
                  "Six ways consciousness could be fundamental, by what each adds to physics",
                  "The more a view adds to the dynamics of matter, the more measurement can say about it.",
                  "\n".join(parts),
                  "Six cards in a row under a wedge that thins from left to right, from views that add a term to the dynamics "
                  "to views that add nothing. " + " ".join("%s: adds %s; constrained by %s." % (name, adds[0].lower() + adds[1:],
                                                                                           limit[0].lower() + limit[1:])
                                                           for name, adds, limit in SIX_WAYS)
                  + " The first three change physics and must answer to it; the last two add no local dynamics; "
                    "non-physical form sits between.")


def fig_unfolding():
    """From toy model m09: the looped network and its loop-free unfolding, drawn from the model's own edge lists."""
    data = model("m09")
    s, r, p = data["series"], data["results"], data["params"]
    steps = p["T"]
    width, height = 760, 398
    loop, forward = SERIES[1], INK_MUTED
    parts = []

    def node(cx, cy, label, strong=False):
        return ('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.5"/>'
                % (fmt(cx), fmt(cy), 13 if strong else 6.5, RAISED, INK_SECONDARY)
                + (text(cx, cy + 4, label, size=11, fill=INK, anchor="middle", weight="600") if strong else ""))

    # Left: the network with a loop. x is the input bit, h1 and h2 threshold units, s the stored parity.
    row = {"x": 150, "h1": 208, "h2": 208, "s": 286}
    column = {"x": 104, "h1": 64, "h2": 144, "s": 104}
    parts.append(text(24, 110, "With a loop", size=12.5, fill=INK, weight="600"))
    for source, target in s["recurrent_graph_edges"]:
        x1, y1, x2, y2 = column[source], row[source], column[target], row[target]
        if source == "s":  # the connections that close the loop, bowed outward
            bow = -44 if target == "h1" else 44
            parts.append('<path d="M%s %sQ%s %s %s %s" fill="none" stroke="%s" stroke-width="2"/>'
                         % (fmt(x1 + (-12 if bow < 0 else 12)), fmt(y1 - 4), fmt(x2 + bow), fmt((y1 + y2) / 2 + 26),
                            fmt(x2 + (-9 if bow < 0 else 9)), fmt(y2 + 10), loop))
            parts.append(arrow(x2 + (-9 if bow < 0 else 9) + (-2 if bow < 0 else 2), y2 + 15, x2 + (-9 if bow < 0 else 9), y2 + 10, loop, 2, 7))
        else:
            dx, dy = x2 - x1, y2 - y1
            length = math.hypot(dx, dy)
            parts.append(arrow(x1 + dx / length * 14, y1 + dy / length * 14, x2 - dx / length * 15, y2 - dy / length * 15, forward, 1.5, 6))
    for name in ("x", "h1", "h2", "s"):
        parts.append(node(column[name], row[name], name, strong=True))
    parts.append(text(104, 128, "input bit", size=11, fill=INK_MUTED, anchor="middle"))
    parts.append(text(104, 320, "running parity", size=11, fill=INK_MUTED, anchor="middle"))
    block, _ = paragraph(24, 348, "%d nodes, %d connections, one loop" % (r["recurrent_nodes"], r["recurrent_edges"]),
                         size=11.5, max_width=200, fill=INK_SECONDARY)
    parts.append(block)

    # Right: the same computation unrolled over the steps, one fresh copy of the units per input bit.
    x0, pitch = 256, 47.2
    rows = {"x": 152, "h1": 214, "h2": 214, "s": 286}
    parts.append(text(232, 110, "Unfolded: no loop, one copy of the units per step", size=12.5, fill=INK, weight="600"))

    def position(name):
        kind, step = name.strip("()").split(",")
        step = int(step)
        centre = x0 + (step - 0.5) * pitch
        if kind == "s":  # each copy of s sits on the boundary between its step and the next
            return x0 + step * pitch, rows["s"]
        return centre + {"x": 0, "h1": -11, "h2": 11}[kind], rows[kind]

    for source, target in s["unfolded_graph_edges"]:
        (x1, y1), (x2, y2) = position(source), position(target)
        carried = source.startswith("(s")
        parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"/>'
                     % (fmt(x1), fmt(y1), fmt(x2), fmt(y2), loop if carried else forward, 1.5 if carried else 1))
    names = sorted({name for edge in s["unfolded_graph_edges"] for name in edge})
    for name in names:
        cx, cy = position(name)
        parts.append(node(cx, cy, ""))
    for step in range(1, steps + 1):
        parts.append(text(x0 + (step - 0.5) * pitch, 132, str(step), size=11, fill=INK_MUTED, anchor="middle"))
    parts.append(text(x0 - 14, 132, "step", size=11, fill=INK_MUTED, anchor="end"))
    for name, label in (("x", "x"), ("h1", "h1, h2"), ("s", "s")):
        parts.append(text(x0 - 14, rows[name] + 4, label, size=11, fill=INK_MUTED, anchor="end"))
    block, _ = paragraph(232, 348, "%d nodes, %d connections, no loop: the same outputs on all %s input sequences of %d bits"
                         % (r["unfolded_nodes"], r["unfolded_edges"], "{:,}".format(r["sequences_compared"]), steps),
                         size=11.5, max_width=330, fill=INK_SECONDARY)
    parts.append(block)
    parts.append(rule(590, 344, 608, 344, loop, 2, "round"))
    block, _ = paragraph(616, 348, "what the loop carried, now passed forward", size=11, max_width=124, fill=INK_SECONDARY)
    parts.append(block)
    return figure(width, height,
                  "A loop, and the loop-free network that behaves the same",
                  "A small network that tracks the parity of its input bits, and its unfolding over %d steps. Toy model m09." % steps,
                  "\n".join(parts),
                  "Two network diagrams. Left: an input x feeds two threshold units, h1 and h2, which feed a unit s holding the "
                  "running parity; s feeds back to h1 and h2, closing a loop. %d nodes and %d connections. Right: the same "
                  "computation unfolded over %d steps into a network with no loop, with a fresh copy of the units for each step "
                  "and each copy of s feeding the next step's units: %d nodes and %d connections. The two give the same "
                  "outputs on all %d input sequences of %d bits."
                  % (r["recurrent_nodes"], r["recurrent_edges"], steps, r["unfolded_nodes"], r["unfolded_edges"],
                     r["sequences_compared"], steps))


# The argument map's words, shared by the wide drawing and the stacked one for narrow screens. Wording follows
# index.md (the turns and the seven findings) and synthesis/verdict.md.
ARGMAP_SEED = "Can dynamics that are kinetic and linear only engender consciousness, in a way that entanglement alone might support?"
ARGMAP_READINGS = [
    ("0", "Read strictly: nothing interacts",
     "Free motion creates no correlation, no computation and no entanglement between its parts.",
     "No, on every theory reviewed"),
    ("1", "Read broadly: effects only add",
     "Weighted sums only: no exclusive-or, no stored bit, no rhythm of its own. The entanglement it makes from Gaussian "
     "states, measured in position and momentum, has an exact classical model.",
     "Not on threshold theories; open on two"),
]
ARGMAP_CHOICE = "So the real choice is among three kinds of \u201cmore\u201d"
ARGMAP_KINDS = [
    (1, "Classical nonlinear organization",
     "Has the evidence: consciousness tracks integrated, differentiated, recurrent activity. Whether the right "
     "organization is enough is open."),
    (2, "Quantum entanglement",
     "Not enough by itself, on this site's reasoning. Requiring it is a claim about substrate, sameness of "
     "computation, or speed. Nothing yet shows it in neural tissue."),
    (3, "Beyond physical mechanism",
     "Constrained in proportion to what it adds to physics. A view that adds nothing is safe from physics and "
     "predicts little."),
]
ARGMAP_END = ("If entanglement kept within a system were required, then on this site's reasoning warm matter would make "
              "it mostly brief and in need of constant renewal by classical, driven processes: the ephemeral sentience "
              "hypothesis, examined here and not endorsed.")
ARGMAP_TITLE = "The argument in one picture"
ARGMAP_SUBTITLE = "From the seed question to the hypothesis the site is named for."


def argmap_description():
    return ("A flow diagram. At the top, the seed question: " + ARGMAP_SEED[0].lower() + ARGMAP_SEED[1:]
            + " It divides into two readings. "
            + " ".join("%s. %s Answer: %s." % (heading, note, answer.lower()) for rung, heading, note, answer in ARGMAP_READINGS)
            + " So the real choice is among three kinds of more. "
            + " ".join("%s: %s" % (heading, note) for family, heading, note in ARGMAP_KINDS)
            + " From quantum entanglement an arrow leads to the last box. " + ARGMAP_END)


def fig_argument_map():
    """The site's argument on one page, drawn wide."""
    width = 760
    parts = []
    parts.append(card(24, 88, 712, 52, stroke=AXIS))
    first, second = ARGMAP_SEED.split(" in a way")
    parts.append(text(380, 112, first, size=13, fill=INK, anchor="middle", weight="600"))
    parts.append(text(380, 130, "in a way" + second, size=13, fill=INK, anchor="middle", weight="600"))
    top = 166
    for x, (rung, heading, note, answer) in zip((24, 390), ARGMAP_READINGS):
        parts.append(arrow(x + 173, 142, x + 173, top - 3, INK_MUTED, 1.5, 6))
        parts.append(card(x, top, 346, 142))
        parts.append(badge(x + 26, top + 26, rung, SERIES[0], radius=12))
        parts.append(text(x + 46, top + 30, heading, size=12.5, fill=INK, weight="600"))
        block, bottom = paragraph(x + 16, top + 54, note, size=11.5, max_width=316, fill=INK_SECONDARY)
        parts.append(block)
        parts.append(text(x + 16, top + 126, answer, size=11.5, fill=INK, weight="600"))
    y = top + 142
    parts.append(arrow(380, y + 4, 380, y + 30, INK_MUTED, 1.5, 6))
    parts.append(text(380, y + 50, ARGMAP_CHOICE, size=12.5, fill=INK, anchor="middle", weight="600"))
    top = y + 66
    for index, (family, heading, note) in enumerate(ARGMAP_KINDS):
        x = 24 + index * 242
        parts.append(card(x, top, 228, 136))
        parts.append('<rect x="%s" y="%s" width="4" height="22" rx="2" fill="%s"/>' % (fmt(x + 14), fmt(top + 14), SERIES[family]))
        parts.append(text(x + 26, top + 30, heading, size=12.5, fill=INK, weight="600"))
        block, _ = paragraph(x + 14, top + 54, note, size=11.5, max_width=202, fill=INK_SECONDARY)
        parts.append(block)
    y = top + 136
    parts.append(arrow(24 + 242 + 114, y + 4, 24 + 242 + 114, y + 26, INK_MUTED, 1.5, 6))
    parts.append(card(24, y + 30, 712, 78, stroke=AXIS))
    block, _ = paragraph(380, y + 55, ARGMAP_END, size=12, max_width=660, fill=INK, anchor="middle")
    parts.append(block)
    height = int(y + 128)
    return figure(width, height, ARGMAP_TITLE, ARGMAP_SUBTITLE, "\n".join(parts), argmap_description())


def fig_argument_map_narrow():
    """The same argument stacked in one column for a phone, where the wide drawing would have to scroll. A spine on
    the left shows the seed question dividing into its two readings; a lane on the right carries the arrow from
    entanglement past the third kind of answer to the hypothesis."""
    width = 380
    left, full = 16, 348
    parts = []
    block, y = paragraph(24, 52, ARGMAP_SUBTITLE, size=12, max_width=332, fill=INK_SECONDARY)
    parts.append(block)
    # The seed question.
    top = y + 6
    lines = wrap(ARGMAP_SEED, 13, 312, bold=True)
    seed_h = 22 + len(lines) * 18
    parts.append(card(left, top, full, seed_h, stroke=AXIS))
    block, _ = paragraph(190, top + 25, ARGMAP_SEED, size=13, max_width=312, fill=INK, weight="600", leading=18, anchor="middle")
    parts.append(block)
    spine_x, spine_top = 30, top + seed_h
    # The two readings, each joined to the spine.
    y = top + seed_h + 18
    joins = []
    for rung, heading, note, answer in ARGMAP_READINGS:
        x, w = 44, 320
        note_lines = wrap(note, 11.5, w - 32)
        h = 54 + len(note_lines) * 16.1 + 28
        parts.append(card(x, y, w, h))
        parts.append(badge(x + 24, y + 24, rung, SERIES[0], radius=12))
        parts.append(text(x + 44, y + 28, heading, size=12.5, fill=INK, weight="600"))
        block, bottom = paragraph(x + 16, y + 52, note, size=11.5, max_width=w - 32, fill=INK_SECONDARY)
        parts.append(block)
        parts.append(text(x + 16, bottom + 8, answer, size=11.5, fill=INK, weight="600"))
        joins.append(y + 24)
        y += h + 12
    parts.append(rule(spine_x, spine_top, spine_x, joins[-1], INK_MUTED, 1.5, cap="round"))
    for join in joins:
        parts.append(arrow(spine_x, join, 43, join, INK_MUTED, 1.5, 6))
    # The real choice.
    parts.append(arrow(190, y - 8, 190, y + 16, INK_MUTED, 1.5, 6))
    block, y = paragraph(190, y + 36, ARGMAP_CHOICE, size=12.5, max_width=300, fill=INK, weight="600", anchor="middle", leading=17)
    parts.append(block)
    y += 2
    lane_x = 356
    out = None
    for family, heading, note in ARGMAP_KINDS:
        x, w = left, 326
        note_lines = wrap(note, 11.5, w - 30)
        h = 50 + len(note_lines) * 16.1 + 6
        parts.append(card(x, y, w, h))
        parts.append('<rect x="%s" y="%s" width="4" height="22" rx="2" fill="%s"/>' % (fmt(x + 14), fmt(y + 14), SERIES[family]))
        parts.append(text(x + 26, y + 30, heading, size=12.5, fill=INK, weight="600"))
        block, _ = paragraph(x + 14, y + 52, note, size=11.5, max_width=w - 30, fill=INK_SECONDARY)
        parts.append(block)
        if family == 2:
            out = y + 25
        y += h + 10
    # From entanglement, along the lane, to the hypothesis.
    end_top = y + 14
    parts.append(rule(x + w, out, lane_x, out, INK_MUTED, 1.5, cap="round"))
    parts.append(arrow(lane_x, out, lane_x, end_top - 2, INK_MUTED, 1.5, 6))
    end_lines = wrap(ARGMAP_END, 12, 312)
    end_h = 24 + len(end_lines) * 16.8
    parts.append(card(left, end_top, full, end_h, stroke=AXIS))
    block, _ = paragraph(190, end_top + 26, ARGMAP_END, size=12, max_width=312, fill=INK, anchor="middle")
    parts.append(block)
    height = int(end_top + end_h + 18)
    return figure(width, height, ARGMAP_TITLE, None, "\n".join(parts), argmap_description())


def fig_hero(narrow=False):
    """The picture at the top of the home page, from toy model m05: one named cycle of entanglement that is made,
    fades and is made again, and under it how much of the time a pair is entangled at three renewal rates.

    It is drawn twice: wide for the page, and narrow (hero-narrow) for phones, where the wide drawing's words
    would be too small to read. Both hold the same curve and the same three shares."""
    data = model("m05")
    s = data["series"]
    lifetime = [(t, c) for t, c in zip(s["sawtooth_t_over_death_time"], s["sawtooth_concurrence"]) if t <= 1.0 + 1e-9]
    peak = lifetime[0][1]
    shares = dict(zip(s["regeneration_period_over_death_time"], s["regeneration_duty_cycle"]))
    words = {1.0: "all of the time", 0.5: "half of the time", 0.2: "a fifth of the time"}
    rows = [(1, "Remade at once"), (2, "After a wait of one lifetime"), (5, "After a wait of four lifetimes")]
    for period, _ in rows:
        if shares[float(period)] not in words:
            raise SystemExit("hero: m05 gives a share of %s for period %s, which the labels do not cover"
                             % (shares[float(period)], period))
    if narrow:
        width, left, right = 440, 24, 416
        shown, base, amplitude, size = 4.0, 196, 124, 15
        bars_top, bar_step, bar_span = 262, 56, 24.0
    else:
        width, left, right = 1000, 150, 960
        shown, base, amplitude, size = 6.0, 176, 116, 15
        bars_top, bar_step, bar_span = 246, 38, 24.0
    unit = (right - left) / shown
    height = bars_top + 3 * bar_step + (4 if narrow else 6)
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" '
             'aria-labelledby="fig-title fig-desc" font-family="%s">' % (width, height, width, height, FONT),
             '<title id="fig-title">Entanglement that is made, fades and is made again</title>',
             '<desc id="fig-desc">From toy model m05. Above, the entanglement of a pair of qubits against time: it is made, '
             'fades as its surroundings disturb it until it is gone (that span is one lifetime), and is made again after a '
             'wait just as long. Below, three bars show how much of the time such a pair is entangled: all of the time when '
             'it is remade at once, half of the time when remade after a wait of one lifetime, a fifth of the time when '
             'remade after a wait of four lifetimes.</desc>',
             '<rect x="0.5" y="0.5" width="%d" height="%d" rx="10" fill="%s" stroke="%s"/>' % (width - 1, height - 1, SURFACE, BORDER)]

    # The named cycle: remade every two lifetimes.
    parts.append(rule(left, base, right, base, AXIS))
    line_points, area = [], []
    start = 0.0
    while start < shown - 1e-9:
        pulse = [(left + (start + t) * unit, base - c / peak * amplitude) for t, c in lifetime]
        if line_points:
            line_points.append((pulse[0][0], base))
        line_points.extend(pulse)
        area.append("M%s %s" % (fmt(pulse[0][0]), fmt(base)) + "".join("L%s %s" % (fmt(x), fmt(y)) for x, y in pulse)
                    + "L%s %sz" % (fmt(pulse[-1][0]), fmt(base)))
        line_points.append((left + min(start + 2.0, shown) * unit, base))
        start += 2.0
    parts.append('<path d="%s" fill="%s" fill-opacity="0.14"/>' % ("".join(area), ACCENT))
    parts.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>'
                 % (" ".join("%s,%s" % (fmt(x), fmt(y)) for x, y in line_points), ACCENT))
    top = base - amplitude
    if narrow:
        parts.append(text(left, 40, "Entanglement of a pair", size=13, fill=INK_MUTED))
    else:
        parts.append(text(left - 18, top + 6, "entangled", size=14, fill=INK_SECONDARY, anchor="end"))
        parts.append(text(left - 18, base + 5, "not", size=14, fill=INK_SECONDARY, anchor="end"))
    parts.append(text(left + 12, top + 10, "made", size=size, fill=INK, weight="600"))
    fade_x = left + (0.38 if narrow else 0.34) * unit
    fade = ["fades as its", "surroundings", "disturb it"] if narrow else ["fades as its", "surroundings disturb it"]
    for index, piece in enumerate(fade):
        parts.append(text(fade_x, top + (40 if narrow else 42) + index * 18, piece, size=size, fill=INK))
    parts.append(text(left + 1.5 * unit, base - 10, "gone", size=size, fill=INK, anchor="middle"))
    parts.append(text(left + 2.0 * unit + 12, top + 10, "made again", size=size, fill=INK, weight="600"))
    # One lifetime, marked under the first pulse.
    mark = base + 14
    parts.append(rule(left, mark, left + unit, mark, INK_MUTED))
    parts.append(rule(left, mark - 4, left, mark + 4, INK_MUTED))
    parts.append(rule(left + unit, mark - 4, left + unit, mark + 4, INK_MUTED))
    parts.append(text(left + unit / 2, mark + 17, "one lifetime", size=12.5, fill=INK_MUTED, anchor="middle"))

    # How much of the time, at three renewal rates: a bar is filled while the pair is entangled.
    bar_left = left if narrow else 300
    bar_right = right if narrow else 760
    bar_unit = (bar_right - bar_left) / bar_span
    for index, (period, label) in enumerate(rows):
        row = bars_top + index * bar_step
        share = words[shares[float(period)]]
        if narrow:
            parts.append(text(left, row, label, size=13.5, fill=INK, weight="600"))
            parts.append(text(right, row, share, size=13.5, fill=INK_SECONDARY, anchor="end"))
            bar_y = row + 10
        else:
            parts.append(text(30, row + 11, label, size=14, fill=INK, weight="600"))
            parts.append(text(right, row + 11, share, size=14, fill=INK_SECONDARY, anchor="end"))
            bar_y = row
        parts.append('<rect x="%s" y="%s" width="%s" height="12" rx="2" fill="%s"/>'
                     % (fmt(bar_left), fmt(bar_y), fmt(bar_right - bar_left), GRID))
        start = 0.0
        while start < bar_span - 1e-9:
            x = bar_left + start * bar_unit
            run = bar_right - bar_left if period == 1 else bar_unit
            parts.append('<rect x="%s" y="%s" width="%s" height="12" rx="2" fill="%s"/>'
                         % (fmt(x), fmt(bar_y), fmt(run), ACCENT))
            start += bar_span if period == 1 else period
    return "\n".join(parts) + "\n</svg>\n"


def fig_hero_narrow():
    return fig_hero(narrow=True)


# From consciousness/unity-argument.md: the premises in the page's words, the status its Assessment gives each
# (label, index into SERIES for the mark), a qualifying note, and the sections of the page that test the premise.
STATUS_HUES = {"Established": 2, "Supported": 0, "Contested": 1}
UNITY_PREMISES = [
    ("1", "Experience is unified: at a given time, a subject's experiences form one experience.",
     ["Supported"], "though disorders of unity are open",
     ["The unity of experience"]),
    ("2", "A unified experience needs a physical basis that is one thing in its own right, not a collection whose "
          "unity exists only in a description of it.",
     ["Contested"], "",
     ["Unity of content need not be unity of vehicle"]),
    ("3", "Classical systems are aggregates: the complete state of a classical system is the list of the states of "
          "its parts, and a system whose state is such a list is a collection, not one thing in its own right.",
     ["Established", "Contested"], "in its first half, for classical particle states; in its second half",
     ["Classical systems need not be mere aggregates", "Integrated information theory, a classical rival"]),
    ("4", "Entangled systems are not aggregates: the state of the whole is not a list of its parts' states, or a "
          "mixture of such lists.",
     ["Established", "Contested"], "as mathematics; as metaphysics",
     ["Holism depends on the interpretation", "Entanglement depends on the division into parts"]),
]
UNITY_CONCLUSION = "So only entangled systems can be the physical basis of a unified experience."
UNITY_TACIT = ("Tacit step: a quantum system that is not entangled is also a list of its parts' states, or a mixture "
               "of such lists. With it the argument is valid.")
UNITY_REMAINING = ["Where one subject ends", "Entanglement is everywhere", "Entanglement in warm tissue is short-lived",
                   "Which kind of entanglement?"]


def fig_unity_argument():
    width = 760
    card_x, card_w, side_x = 24, 436, 484
    parts = [dot_legend(24, 86, [(SERIES[STATUS_HUES[name]], name) for name in ("Established", "Supported", "Contested")])]
    parts.append(text(side_x, 86, "Tested on the page under", size=11, fill=INK_MUTED))
    y = 104
    for number, statement, statuses, note, sections in UNITY_PREMISES:
        block, bottom = paragraph(card_x + 46, y + 25, statement, size=12, max_width=card_w - 62, fill=INK, leading=16.5)
        notes = [piece.strip() for piece in note.split(";")] if note else []
        status_parts = []
        status_y = bottom + 6
        for index, name in enumerate(statuses):  # one line for each status the premise carries
            status_parts.append(key_dot(card_x + 51, status_y - 4, SERIES[STATUS_HUES[name]]))
            label = name
            if index < len(notes):
                label += (", " if len(statuses) > 1 else " (") + notes[index] + ("" if len(statuses) > 1 else ")")
            status_parts.append(text(card_x + 61, status_y, label, size=11, fill=INK_SECONDARY))
            status_y += 16
        card_bottom = status_y - 16 + 14
        parts.append(card(card_x, y, card_w, card_bottom - y))
        parts.append(badge(card_x + 24, y + 26, number, INK_MUTED, radius=12, size=12.5))
        parts.append(block)
        parts += status_parts
        side_y = y + 25
        for section in sections:
            parts.append(rule(side_x, side_y - 4, side_x + 8, side_y - 4, AXIS))
            sub, side_y = paragraph(side_x + 14, side_y, section, size=11.5, max_width=238, fill=INK_SECONDARY)
            parts.append(sub)
            side_y += 4
        if number == UNITY_PREMISES[-1][0]:  # the premises together lead to the conclusion; they are not a chain
            parts.append(arrow(card_x + card_w / 2, card_bottom + 3, card_x + card_w / 2, card_bottom + 17, INK_MUTED, 1.5, 6))
        y = card_bottom + 20
    parts.append(card(24, y, 712, 46, stroke=AXIS))
    parts.append(badge(48, y + 23, "5", INK_MUTED, radius=12, size=12.5))
    parts.append(text(70, y + 28, UNITY_CONCLUSION, size=12.5, fill=INK, weight="600"))
    block, bottom = paragraph(24, y + 46 + 24, UNITY_TACIT, size=11, max_width=700, fill=INK_MUTED)
    parts.append(block)
    y = bottom + 12
    parts.append(text(24, y, "Four problems remain even if all four premises are granted:", size=11.5, fill=INK_SECONDARY))
    y += 12
    x = 24
    for name in UNITY_REMAINING:
        chip = text_width(name, 11.5) * 0.93 + 24
        if x + chip > 736:
            x, y = 24, y + 34
        parts.append(card(x, y, chip, 26, rx=13))
        parts.append(text(x + 12, y + 17, name, size=11.5, fill=INK))
        x += chip + 8
    height = int(y + 26 + 22)
    return figure(width, height,
                  "The unity argument, premise by premise",
                  "The strongest case that only entanglement could support consciousness, and where it can be resisted.",
                  "\n".join(parts), unity_description())


def fig_unity_argument_narrow():
    """The unity argument stacked for a phone: each premise's card carries its status and, under it, the sections of
    the page that test it, which sit in a side column in the wide drawing."""
    width, left, full = 380, 16, 348
    parts = []
    block, y = paragraph(24, 52, "The strongest case that only entanglement could support consciousness, and where it can be "
                         "resisted.", size=12, max_width=332, fill=INK_SECONDARY)
    parts.append(block)
    y += 10
    parts.append(dot_legend(24, y, [(SERIES[STATUS_HUES[name]], name) for name in ("Established", "Supported", "Contested")], gap=16))
    y += 14
    text_x, text_w = left + 46, full - 62
    for number, statement, statuses, note, sections in UNITY_PREMISES:
        inner = []
        block, bottom = paragraph(text_x, y + 25, statement, size=12, max_width=text_w, fill=INK, leading=16.5)
        inner.append(block)
        notes = [piece.strip() for piece in note.split(";")] if note else []
        status_y = bottom + 6
        for index, name in enumerate(statuses):
            label = name
            if index < len(notes):
                label += (", " if len(statuses) > 1 else " (") + notes[index] + ("" if len(statuses) > 1 else ")")
            inner.append(key_dot(text_x + 5, status_y - 4, SERIES[STATUS_HUES[name]]))
            sub, after = paragraph(text_x + 15, status_y, label, size=11, max_width=text_w - 15, fill=INK_SECONDARY)
            inner.append(sub)
            status_y = after + 2
        inner.append(text(text_x, status_y + 6, "Tested on the page under", size=10.5, fill=INK_MUTED))
        side_y = status_y + 22
        for section in sections:
            inner.append(rule(text_x, side_y - 4, text_x + 7, side_y - 4, AXIS))
            sub, side_y = paragraph(text_x + 13, side_y, section, size=11.5, max_width=text_w - 13, fill=INK_SECONDARY)
            inner.append(sub)
            side_y += 2
        card_bottom = side_y - 2
        parts.append(card(left, y, full, card_bottom - y))
        parts.append(badge(left + 24, y + 26, number, INK_MUTED, radius=12, size=12.5))
        parts += inner
        y = card_bottom + 10
    parts.append(arrow(left + full / 2, y - 7, left + full / 2, y + 9, INK_MUTED, 1.5, 6))
    y += 14
    lines = wrap(UNITY_CONCLUSION, 12.5, text_w, bold=True)
    h = 22 + len(lines) * 17
    parts.append(card(left, y, full, h, stroke=AXIS))
    parts.append(badge(left + 24, y + 24, "5", INK_MUTED, radius=12, size=12.5))
    block, _ = paragraph(text_x, y + 28, UNITY_CONCLUSION, size=12.5, max_width=text_w, fill=INK, weight="600", leading=17)
    parts.append(block)
    block, bottom = paragraph(24, y + h + 22, UNITY_TACIT, size=11, max_width=332, fill=INK_MUTED)
    parts.append(block)
    block, y = paragraph(24, bottom + 10, "Four problems remain even if all four premises are granted:", size=11.5,
                         max_width=332, fill=INK_SECONDARY)
    parts.append(block)
    y -= 4
    x = 24
    for name in UNITY_REMAINING:
        chip = text_width(name, 11.5) * 0.93 + 24
        if x + chip > width - 16:
            x, y = 24, y + 34
        parts.append(card(x, y, chip, 26, rx=13))
        parts.append(text(x + 12, y + 17, name, size=11.5, fill=INK))
        x += chip + 8
    height = int(y + 26 + 20)
    return figure(width, height, "The unity argument, premise by premise", None, "\n".join(parts), unity_description())


def unity_description():
    return ("Four premises that together lead to a conclusion, each premise marked with its status and with the "
            "sections of the page that test it. "
            + " ".join("Premise %s: %s Status: %s%s. Tested under: %s." % (
                number, statement, " and ".join(statuses), (" (" + note + ")") if note else "", "; ".join(sections))
                for number, statement, statuses, note, sections in UNITY_PREMISES)
            + " Conclusion: " + UNITY_CONCLUSION + " " + UNITY_TACIT
            + " Four problems remain even if all four premises are granted: " + "; ".join(UNITY_REMAINING) + ".")


# The table "The gap between the measurements and a conscious moment" on evidence/microtubules.md, for the
# "microtubule-gap" figure: label, low and high in seconds, value as printed, basis, source key.
# The fluorescence row says only "nanoseconds"; it is drawn at one nanosecond, the value the page's own arithmetic uses.
MICROTUBULE_GAP = [
    ("Modeled tubulin dipole oscillations (one cycle)", 1.4e-15, 2.1e-15, "1.4 to 2.1 fs", "modeled"),         # craddock2017
    ("Electronic decoherence observed in molecules", 10e-15, 30e-12, "10 fs to 30 ps", "critics' summary"),     # reimers2014
    ("Microtubule kink decoherence (Tegmark)", 1e-13, 1e-13, "about 10⁻¹³ s", "calculated"),                    # tegmark2000
    ("Tryptophan fluorescence in the migration experiment", 1e-9, 1e-9, "nanoseconds", "measured"),             # kalra2023
    ("Decoherence with Orch OR inputs (Hagan et al.)", 1e-5, 1e-4, "10⁻⁵ to 10⁻⁴ s", "calculated by proponents"),  # hagan2002
    ("One Orch OR conscious event", 0.025, 0.025, "25 ms", "proposed"),                                         # hameroff2014
]


def fig_microtubule_gap():
    width = 760
    plot_left, plot_right = 330, 720
    low_exp, high_exp = -16, 0
    top, row_height = 118, 30
    rows_bottom = top + row_height * len(MICROTUBULE_GAP)
    panel = Panel(plot_left, top, plot_right - plot_left, rows_bottom - top, (10.0 ** low_exp, 10.0 ** high_exp), (0, 1), x_log=True)
    labelled = list(range(low_exp, high_exp + 1, 2))
    units = {-15: "fs", -12: "ps", -9: "ns", -6: "µs", -3: "ms", 0: "s"}
    outside = []
    panel.x_grid([10.0 ** e for e in labelled], top=top, bottom=rows_bottom)
    y = top
    for index, (label, low, high, value, basis) in enumerate(MICROTUBULE_GAP):
        centre = y + row_height / 2
        last = index == len(MICROTUBULE_GAP) - 1
        color = SERIES[1] if last else SERIES[0]
        outside.append(text(24, centre - 1, label, size=11.5, fill=INK))
        outside.append(text(24, centre + 12, basis, size=10.5, fill=INK_MUTED))
        x0, x1 = panel.range_mark(low, high, centre, color, "%s: %s (%s)" % (label, value, basis))
        # The value goes to the right of its mark, except where the bracket below needs that space.
        if x1 + 10 + text_width(value, 11) <= plot_right and index < len(MICROTUBULE_GAP) - 2:
            panel.parts.append(text(x1 + 10, centre + 4, value, size=11, fill=INK_SECONDARY))
        else:
            panel.parts.append(text(x0 - 10, centre + 4, value, size=11, fill=INK_SECONDARY, anchor="end"))
        y += row_height
    # The gap the page measures: from the proponents' longest calculated time to the event the theory needs.
    x_a, x_b = panel.px(1e-4), panel.px(0.025)
    gap_y = top + row_height * (len(MICROTUBULE_GAP) - 1) + 3
    panel.parts.append('<path d="M%s %sv-6h%sv6" fill="none" stroke="%s" stroke-width="1.5"/>'
                       % (fmt(x_a), fmt(gap_y), fmt(x_b - x_a), INK_MUTED))
    panel.parts.append(text((x_a + x_b) / 2, gap_y - 11, "250 times", size=11, fill=INK_SECONDARY, anchor="middle"))
    base = rows_bottom + 6
    panel.parts.append(rule(plot_left, base, plot_right, base, AXIS))
    for exponent in range(low_exp, high_exp + 1):
        x = panel.px(10.0 ** exponent)
        panel.parts.append(rule(x, base, x, base + (5 if exponent in labelled else 3), AXIS))
    for exponent in labelled:
        x = panel.px(10.0 ** exponent)
        panel.parts.append(text(x, base + 19, decade(exponent), size=11, fill=INK_MUTED, anchor="middle",
                                extra='font-variant-numeric="tabular-nums"'))
    for exponent, unit in units.items():
        panel.parts.append(text(panel.px(10.0 ** exponent), base + 33, unit, size=10.5, fill=INK_MUTED, anchor="middle"))
    panel.parts.append(text((plot_left + plot_right) / 2, base + 53, "time in seconds (logarithmic scale)", size=11,
                            fill=INK_MUTED, anchor="middle"))
    legend_svg, _ = legend(24, 96, [(SERIES[0], "measured, modeled or calculated for microtubules and molecules"),
                                    (SERIES[1], "what the theory needs")])
    height = int(base + 74)
    described = "; ".join("%s, %s (%s)" % (label, value, basis) for label, low, high, value, basis in MICROTUBULE_GAP)
    return figure(width, height,
                  "From the fastest motions to a conscious moment: the gap Orch OR has to close",
                  "Times from the table on this page. A dot is a single value; a line spans a range.",
                  "\n".join([legend_svg] + outside + [panel.render()]),
                  "Range chart on a logarithmic time axis from 10^-16 seconds to 1 second. " + described
                  + ". A bracket marks the gap between the proponents' longest calculated decoherence time, 10^-4 seconds, "
                    "and the 25 millisecond event: a factor of 250.")


# Wording follows synthesis/constellation.md, section "What the tie could do: three readings".
CONSTELLATION_READINGS = [
    ("1  Fuel", "The store supplies content, or whatever sustains experience, down the tie.",
     "Excluded for entanglement alone: what is done at one end changes nothing that can be seen at the other."),
    ("2  Anchor", "Nothing flows. The subject is the joint state of brain and store.",
     "Not excluded. The tie must still be made, kept against the surroundings and bounded; no test yet."),
    ("3  Record", "Each experience leaves lasting traces in the world outside the brain.",
     "True of ordinary records. They are copies in the surroundings, not entanglement, and nothing reads them back."),
]


def fig_constellation():
    """From synthesis/constellation.md: the three readings of the tie between a brain and a lasting store."""
    width = 760
    panel_width, panel_height, top = 224, 156, 96
    link = SERIES[0]
    parts = []

    def node(cx, cy, label, radius=17):
        return ('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (fmt(cx), fmt(cy), radius, SURFACE, INK_SECONDARY)
                + text(cx, cy + 4.5, label, size=12.5, fill=INK, anchor="middle", weight="600"))

    def lens(x1, x2, cy, bulge, width_px=2, opacity=1):
        mid = (x1 + x2) / 2
        return ('<path d="M%s %sQ%s %s %s %sQ%s %s %s %s" fill="none" stroke="%s" stroke-width="%s" stroke-opacity="%s" stroke-linecap="round"/>'
                % (fmt(x1), fmt(cy), fmt(mid), fmt(cy - bulge), fmt(x2), fmt(cy), fmt(mid), fmt(cy + bulge), fmt(x1), fmt(cy),
                   link, width_px, opacity))

    bottoms = []
    for index, (heading, claim, verdict) in enumerate(CONSTELLATION_READINGS):
        x = 24 + index * (panel_width + 20)
        cy = top + panel_height / 2 + 4
        bx, sx = x + 58, x + panel_width - 58
        parts.append(card(x, top, panel_width, panel_height))
        parts.append(text(bx, top + 24, "brain", size=11, fill=INK_MUTED, anchor="middle"))
        parts.append(text(sx, top + 24, "store" if index < 2 else "surroundings", size=11, fill=INK_MUTED, anchor="middle"))
        if index == 0:
            parts.append(lens(bx, sx, cy, 30))
            # the supposed flow, from the store to the brain, and the bar that stops it
            parts.append(arrow(sx - 24, cy - 42, bx + 24, cy - 42, INK_MUTED, 1.5, 6))
            mid = (bx + sx) / 2
            parts.append(rule(mid - 7, cy - 51, mid + 7, cy - 33, INK, 2, cap="round"))
            parts.append(rule(mid - 7, cy - 33, mid + 7, cy - 51, INK, 2, cap="round"))
            parts.append(text(x + panel_width / 2, top + panel_height - 12, "no signal passes", size=11, fill=INK_SECONDARY, anchor="middle"))
        elif index == 1:
            parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="29" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="4 4"/>'
                         % (fmt(bx - 29), fmt(cy - 29), fmt(sx - bx + 58), 58, INK_MUTED))
            parts.append(lens(bx, sx, cy, 18))
            parts.append(text(x + panel_width / 2, top + panel_height - 12, "one subject, in two places", size=11, fill=INK_SECONDARY, anchor="middle"))
        else:
            # records: copies carried off into the surroundings, drawn in the color of classical organization
            for k in range(6):
                angle = math.radians(-50 + k * 20)
                ex, ey = bx + 34 + 92 * math.cos(angle), cy - 44 * math.sin(angle)
                parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1" stroke-opacity="0.8"/>'
                             % (fmt(bx + 17 * math.cos(angle)), fmt(cy - 17 * math.sin(angle)), fmt(ex), fmt(ey), SERIES[1]))
                parts.append('<circle cx="%s" cy="%s" r="3.5" fill="%s"/>' % (fmt(ex), fmt(ey), SERIES[1]))
            parts.append(text(x + panel_width / 2, top + panel_height - 12, "copies, carried away", size=11, fill=INK_SECONDARY, anchor="middle"))
        parts.append(node(bx, cy, "B"))
        if index < 2:
            parts.append(node(sx, cy, "S"))
        parts.append(text(x, top + panel_height + 26, heading, size=12.5, fill=INK, weight="600"))
        block, after = paragraph(x, top + panel_height + 45, claim, size=11.5, max_width=panel_width - 4, fill=INK_SECONDARY)
        parts.append(block)
        bottoms.append((x, after))
    line = max(after for _, after in bottoms) + 6
    parts.append(rule(24, line, width - 24, line, GRID))
    ends = []
    for index, (heading, claim, verdict) in enumerate(CONSTELLATION_READINGS):
        x = 24 + index * (panel_width + 20)
        block, after = paragraph(x, line + 22, verdict, size=11.5, max_width=panel_width - 4, fill=INK)
        parts.append(block)
        ends.append(after)
    parts.append(dot_legend(24, 74, [(link, "entanglement"), (SERIES[1], "ordinary records")]))
    height = int(max(ends) + 12)
    return figure(width, height,
                  "What a tie to a lasting store could do",
                  "Three readings of the hypothesis, and how each stands.",
                  "\n".join(parts),
                  "Three panels, each with a brain and a store. " + " ".join(
                      "%s: %s %s" % (heading.split("  ")[1], claim, verdict) for heading, claim, verdict in CONSTELLATION_READINGS))


# From synthesis/thread.md: the hypothesis in its three parts, one panel each. The wording follows the page's
# statement of H1, H2 and H3 and its verdict by part; the panels carry no numbers.
THREAD_PARTS = [
    ("H1  Smoothness from entanglement",
     "Every system becomes entangled with its surroundings. The fine quantum structure is washed out, "
     "and what is left looks classical and smooth.",
     "Supported, as physics"),
    ("H2  A particular set, held",
     "A chosen pattern of entanglement outlasts the scrambling only if something shields it or keeps "
     "correcting it.",
     "Established, engineered only"),
    ("H3  The thread",
     "That held pattern is what ties the experience a life has built up to consciousness now.",
     "Speculative"),
]
THREAD_LABELS = ["entangled with everything around it", "a chosen set, shielded or corrected", "one pattern, kept through time?"]


def fig_thread():
    """From synthesis/thread.md: generic entanglement, a particular set held against scrambling, and the thread."""
    width = 760
    panel_width, panel_height, top = 224, 150, 96
    link = SERIES[0]
    shield = SERIES[1]
    parts = []
    lowest = 0.0

    def body(cx, cy, label, radius=15):
        out = '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="1.5"/>' % (fmt(cx), fmt(cy), radius, SURFACE, INK_SECONDARY)
        if label:
            out += text(cx, cy + 4.5, label, size=12.5, fill=INK, anchor="middle", weight="600")
        return out

    def speck(cx, cy, opacity=1.0):
        return '<circle cx="%s" cy="%s" r="3.5" fill="%s" fill-opacity="%s"/>' % (fmt(cx), fmt(cy), INK_MUTED, opacity)

    for index, (heading, caption, status) in enumerate(THREAD_PARTS):
        x = 24 + index * (panel_width + 20)
        cx, cy = x + panel_width / 2, top + panel_height / 2 - 8
        parts.append(card(x, top, panel_width, panel_height))
        if index == 0:
            # one system, thinly entangled with everything around it
            for k in range(14):
                angle = math.radians(k * 360.0 / 14 + 8)
                radius = 50 if k % 2 == 0 else 38
                ex, ey = cx + radius * math.cos(angle) * 1.55, cy - radius * math.sin(angle) * 0.98
                parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1" stroke-opacity="0.75"/>'
                             % (fmt(cx), fmt(cy), fmt(ex), fmt(ey), link))
                parts.append(speck(ex, ey))
            parts.append(body(cx, cy, ""))
        elif index == 1:
            # a chosen set with strong links among its members, inside a shield; the surroundings kept out
            half_w, half_h = 52, 44
            nodes = [(cx - 28, cy), (cx, cy - 24), (cx + 28, cy), (cx, cy + 24)]
            for a, b in ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2)):
                parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                             % (fmt(nodes[a][0]), fmt(nodes[a][1]), fmt(nodes[b][0]), fmt(nodes[b][1]), link))
            for nx, ny in nodes:
                parts.append(body(nx, ny, "", radius=8))
            parts.append('<rect x="%s" y="%s" width="%s" height="%s" rx="14" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="5 4"/>'
                         % (fmt(cx - half_w), fmt(cy - half_h), fmt(2 * half_w), fmt(2 * half_h), shield))
            for side in (-1, 1):
                for k, dy in enumerate((-34, -12, 12, 34)):
                    ex = cx + side * (half_w + 34 + (8 if k % 2 else 0))
                    ey = cy + dy
                    stop = cx + side * (half_w + 7)
                    parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1" stroke-opacity="0.45"/>'
                                 % (fmt(ex), fmt(ey), fmt(stop), fmt(ey * 0.4 + cy * 0.6), link))
                    parts.append(speck(ex, ey))
        else:
            # one line through a row of moments, from what was built up to what is experienced now
            x0, x1 = x + 26, x + panel_width - 26
            parts.append('<path d="M%s %sC%s %s %s %s %s %s" fill="none" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                         % (fmt(x0), fmt(cy + 10), fmt(x0 + 60), fmt(cy - 26), fmt(x1 - 60), fmt(cy + 30), fmt(x1), fmt(cy - 8), link))
            for k in range(5):
                t = k / 4.0
                # the same cubic, evaluated at five points
                px = ((1 - t) ** 3) * x0 + 3 * ((1 - t) ** 2) * t * (x0 + 60) + 3 * (1 - t) * t * t * (x1 - 60) + (t ** 3) * x1
                py = ((1 - t) ** 3) * (cy + 10) + 3 * ((1 - t) ** 2) * t * (cy - 26) + 3 * (1 - t) * t * t * (cy + 30) + (t ** 3) * (cy - 8)
                parts.append(body(px, py, "", radius=6.5))
            parts.append(text(x0 - 8, top + 26, "built up over a life", size=11, fill=INK_MUTED))
            parts.append(text(x1 + 8, top + 26, "now", size=11, fill=INK_MUTED, anchor="end"))
        parts.append(text(x + panel_width / 2, top + panel_height - 12, THREAD_LABELS[index], size=11, fill=INK_SECONDARY, anchor="middle"))
        parts.append(text(x, top + panel_height + 26, heading, size=12.5, fill=INK, weight="600"))
        block, after = paragraph(x, top + panel_height + 45, caption, size=11.5, max_width=panel_width - 4, fill=INK_SECONDARY)
        parts.append(block)
        lowest = max(lowest, after)
        if index < 2:
            parts.append(arrow(x + panel_width + 3, top + panel_height / 2, x + panel_width + 17, top + panel_height / 2, INK_MUTED, 1.5, 6))
    status_y = lowest + 12
    for index, (_, _, status) in enumerate(THREAD_PARTS):
        x = 24 + index * (panel_width + 20)
        parts.append(rule(x, status_y - 15, x + panel_width, status_y - 15, BORDER, 1))
        parts.append(text(x, status_y + 2, "Status", size=10.5, fill=INK_MUTED, weight="600"))
        parts.append(text(x + 44, status_y + 2, status, size=11.5, fill=INK))
    height = int(status_y + 26)
    return figure(width, height,
                  "A thread held against chaos, in three claims",
                  "What the hypothesis says at each step, and how far the evidence goes with it.",
                  "\n".join(parts),
                  "Three panels. First, one system joined by thin links to many small bodies around it: every system is "
                  "entangled with its surroundings, and what is left looks classical and smooth; supported, as physics. "
                  "Second, four bodies joined to each other by strong links inside a dashed shield that keeps the "
                  "surrounding bodies out: a chosen pattern outlasts the scrambling only if something shields or corrects "
                  "it; established in engineered systems only. Third, a single line running through a row of five beads, from "
                  "what was built up over a life to now: that held pattern as the thread; speculative.")


# ----------------------------------------------------------------------------
# Figure: solar-budget (values typed in from the research record; page docs/beyond/sun.md)
# ----------------------------------------------------------------------------
# Power flows at Earth's surface, in watts. Each row: (group, label, low, high, value as printed, basis).
# If the page docs/beyond/sun.md changes one of these numbers, change it here too.
SOLAR_BUDGET_GROUPS = [
    "Sunlight at Earth",
    "Driven by that sunlight",
    "For scale: other flows",
]
SOLAR_BUDGET = [
    # prsa2016 (C32): nominal total solar irradiance 1361 W/m2 and nominal equatorial Earth radius 6.3781e6 m.
    # 1361 x pi x (6.3781e6)^2 = 1.739e17 W, the sunlight falling on Earth's disk.
    (0, "Intercepted by Earth's disk", 1.739e17, 1.739e17, "174,000 TW", "computed"),
    # wu2010 and lineweaver2008 (C32): typical shortwave albedo 0.30, so 70% is absorbed: 0.70 x 1.739e17 = 1.218e17 W.
    (0, "Absorbed (30% is reflected)", 1.218e17, 1.218e17, "122,000 TW", "computed"),
    # kleidon2012 (C32): "the total power generated from radiative heating gradients is of the order of 6000 TW"
    # (6070 TW in the paper's summary); an upper estimate at maximum efficiency.
    (1, "Heat engines of air and sea, at most", 6.07e15, 6.07e15, "about 6,000 TW", "estimated"),
    # kleidon2012 (C32): "About 1000 TW are dissipated by frictional dissipation by the large-scale atmospheric circulation".
    (1, "Friction of the large-scale winds", 1.0e15, 1.0e15, "about 1,000 TW", "estimated"),
    # kleidon2012 (C32): "about 560 TW are associated with lifting water to the height at which it condenses".
    (1, "Lifting water for rain", 5.6e14, 5.6e14, "about 560 TW", "estimated"),
    # kleidon2012 (C32): photosynthesis yields "a generation rate of chemical free energy of about 215 TW".
    (1, "Photosynthesis", 2.15e14, 2.15e14, "about 215 TW", "estimated"),
    # kleidon2012 (C32): "human activity, therefore, consumes about ... 47 TW" (fuel use plus appropriated plant growth).
    (2, "Human activity, fuels and harvests", 4.7e13, 4.7e13, "about 47 TW", "estimated"),
    # davies2010 (C32): Earth's surface heat flux, "Our final preferred estimate is 47 +- 2 TW".
    (2, "Heat from Earth's interior", 4.7e13, 4.7e13, "47 TW", "measured"),
    # egbert2000 (C32): 1 TW dissipated in the deep ocean is "25-30% of the total dissipation", so 3.3 to 4 TW;
    # kleidon2012 (C32): "around 5 TW". The range drawn is 3.3 to 5 TW.
    (2, "Tides", 3.3e12, 5.0e12, "3 to 5 TW", "measured and estimated"),
]


def fig_solar_budget():
    width = 760
    plot_left, plot_right = 330, 726
    low_exp, high_exp = 12, 18
    header_height, row_height = 26, 21
    top = 78
    groups = [[row for row in SOLAR_BUDGET if row[0] == index] for index in range(len(SOLAR_BUDGET_GROUPS))]
    rows_bottom = top + header_height * len(groups) + row_height * len(SOLAR_BUDGET)
    panel = Panel(plot_left, top, plot_right - plot_left, rows_bottom - top, (10.0 ** low_exp, 10.0 ** high_exp), (0, 1),
                  x_log=True)
    decades = list(range(low_exp, high_exp + 1))
    units = {12: "1 TW", 15: "1,000 TW", 18: "a million TW"}
    outside = []
    y = top
    for index, rows in enumerate(groups):
        color = SERIES[index]
        key_y = y + 17
        outside.append('<line x1="24" y1="%s" x2="42" y2="%s" stroke="%s" stroke-width="2" stroke-linecap="round"/>'
                       % (fmt(key_y - 4), fmt(key_y - 4), color))
        outside.append('<circle cx="33" cy="%s" r="3.5" fill="%s" stroke="%s" stroke-width="1.5"/>'
                       % (fmt(key_y - 4), color, SURFACE))
        outside.append(text(48, key_y, SOLAR_BUDGET_GROUPS[index], size=12, fill=INK, weight="600"))
        y += header_height
        band_top, band_bottom = y, y + row_height * len(rows)
        panel.x_grid([10.0 ** e for e in decades], top=band_top, bottom=band_bottom)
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
    for exponent in decades:
        x = panel.px(10.0 ** exponent)
        panel.parts.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1"/>'
                           % (fmt(x), fmt(base), fmt(x), fmt(base + 5), AXIS))
        panel.parts.append(text(x, base + 19, decade(exponent), size=11, fill=INK_MUTED, anchor="middle",
                                extra='font-variant-numeric="tabular-nums"'))
        if exponent in units:
            anchor = "start" if exponent == low_exp else ("end" if exponent == high_exp else "middle")
            shift = -12 if exponent == low_exp else (12 if exponent == high_exp else 0)
            panel.parts.append(text(x + shift, base + 33, units[exponent], size=10.5, fill=INK_MUTED, anchor=anchor))
    panel.parts.append(text((plot_left + plot_right) / 2, base + 53, "power in watts (logarithmic scale)",
                            size=11, fill=INK_MUTED, anchor="middle"))
    height = int(base + 76)
    body = "\n".join(outside + [panel.render()])
    described = "; ".join("%s, %s (%s)" % (label, value, basis) for _, label, _, _, value, basis in SOLAR_BUDGET)
    return figure(width, height,
                  "Sunlight dwarfs every other flow of power at Earth's surface",
                  "A dot is a single estimate; a line spans a range. The Sun's whole output, 3.8 × 10²⁶ W, is far off the scale.",
                  body,
                  "Dot chart on a logarithmic power axis from 10^12 to 10^18 watts, in three groups. " + described + ".")


# Wording follows consciousness/strange-loops.md ("What a strange loop is" and "Does a strange loop survive
# unfolding?"). The three levels are the ones that page takes from Hofstadter's account of the brain: the
# substrate, the symbols it supports, and the symbol that stands for the system itself. A diagram, with no
# numbers of its own.
STRANGE_LOOP_LEVELS = [
    ("Self-symbol", "stands for the system itself"),
    ("Symbols", "stand for things in the world"),
    ("Substrate", "neurons firing, or gates switching"),
]
STRANGE_LOOP_UP = "read at a higher level"
STRANGE_LOOP_CLOSE = "the top level acts back on the bottom"
STRANGE_LOOP_LEFT = ("Going up through the levels leads back to the start. On Hofstadter's account "
                     "this closing of the levels is what a self is.")
STRANGE_LOOP_RIGHT = ("Run for a fixed number of steps, the loop can be laid out as a chain: each copy acts on the "
                      "next one, and no path returns to where it began.")
STRANGE_LOOP_KEY = "the step that closes the loop, and the same step passed forward"


def fig_strange_loop():
    """A strange loop and its unfolding. Follows consciousness/strange-loops.md; carries no numbers."""
    width, height = 760, 432
    loop, forward = SERIES[1], INK_MUTED
    parts = []

    # Left: three levels, with the top one acting back on the bottom one.
    parts.append(text(24, 88, "A strange loop: the levels close", size=12.5, fill=INK, weight="600"))
    left, card_width, card_height, gap = 36, 226, 56, 28
    tops = [106 + index * (card_height + gap) for index in range(3)]
    for (name, gloss), top in zip(STRANGE_LOOP_LEVELS, tops):
        parts.append(card(left, top, card_width, card_height))
        parts.append(text(left + 14, top + 23, name, size=12.5, fill=INK, weight="600"))
        block, _ = paragraph(left + 14, top + 42, gloss, size=11, max_width=card_width - 28, fill=INK_SECONDARY)
        parts.append(block)
    middle = left + 56
    for lower, upper in ((tops[2], tops[1]), (tops[1], tops[0])):
        parts.append(arrow(middle, lower - 3, middle, upper + card_height + 3, forward, 1.5, 6))
        parts.append(text(middle + 10, (lower + upper + card_height) / 2 + 4, STRANGE_LOOP_UP, size=10.5, fill=INK_MUTED))
    edge = left + card_width
    bend = edge + 24
    y_top, y_bottom = tops[0] + card_height / 2, tops[2] + card_height / 2
    parts.append('<path d="M%s %sH%sV%sH%s" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round" '
                 'stroke-linecap="round"/>' % (fmt(edge + 2), fmt(y_top), fmt(bend), fmt(y_bottom), fmt(edge + 9), loop))
    parts.append(arrow(edge + 10, y_bottom, edge + 2, y_bottom, loop, 2, 7))
    block, _ = paragraph(bend + 10, (y_top + y_bottom) / 2 - 16, STRANGE_LOOP_CLOSE, size=10.5, max_width=84,
                         fill=INK_SECONDARY)
    parts.append(block)
    block, _ = paragraph(24, 354, STRANGE_LOOP_LEFT, size=11.5, max_width=336, fill=INK_SECONDARY)
    parts.append(block)

    # Right: the same three levels copied once per step; what closed the loop now runs forward to the next copy.
    start, pitch, small_width, small_height = 404, 112, 90, 30
    rows = [118, 196, 274]
    parts.append(text(392, 88, "Unfolded: a chain that never returns", size=12.5, fill=INK, weight="600"))
    for step in range(3):
        x = start + step * pitch
        for (name, _), top in zip(STRANGE_LOOP_LEVELS, rows):
            parts.append(card(x, top, small_width, small_height, rx=6))
            parts.append(text(x + small_width / 2, top + 19, name.lower(), size=10.5, fill=INK_SECONDARY, anchor="middle"))
        for lower, upper in ((rows[2], rows[1]), (rows[1], rows[0])):
            parts.append(arrow(x + small_width / 2, lower - 3, x + small_width / 2, upper + small_height + 3, forward, 1.5, 6))
        parts.append(text(x + small_width / 2, 110, "step %d" % (step + 1), size=10.5, fill=INK_MUTED, anchor="middle"))
        x_from, y_from = x + small_width + 2, rows[0] + small_height / 2
        if step < 2:
            parts.append(arrow(x_from, y_from, x + pitch - 2, rows[2] + small_height / 2, loop, 2, 7))
        else:
            parts.append(rule(x_from, y_from, x_from + 9, y_from + 62, loop, 2, "round"))
            parts.append(text(x_from + 12, y_from + 82, "…", size=14, fill=INK_MUTED, anchor="middle"))
    block, _ = paragraph(392, 354, STRANGE_LOOP_RIGHT, size=11.5, max_width=344, fill=INK_SECONDARY)
    parts.append(block)

    parts.append(rule(24, 410, 42, 410, loop, 2, "round"))
    parts.append(text(50, 414, STRANGE_LOOP_KEY, size=11, fill=INK_SECONDARY))
    return figure(width, height,
                  "A loop through levels, and the same steps laid out as a chain",
                  "What Hofstadter calls a strange loop, beside its loop-free unfolding. A diagram of the page, not data.",
                  "\n".join(parts),
                  "Two diagrams. Left: three levels stacked, from the bottom a substrate (neurons firing, or gates "
                  "switching), symbols (which stand for things in the world) and a self-symbol (which stands for the "
                  "system itself). Arrows lead upward from each level to the next, marked read at a higher "
                  "level, and one arrow returns from the self-symbol to the substrate: the top level acts back on the "
                  "bottom, closing the loop. Right: the same three levels copied three times, for steps 1, 2 and 3. Within "
                  "each copy the arrows lead upward, and the self-symbol of each step acts on the substrate of the next "
                  "step, so the arrows form a chain that never returns to its start.")


# From beyond/wu-li.md ("What the book claims, and where each claim stands"): five claims of The Dancing Wu Li
# Masters (1979), each with a mark for how it stands now. The wording follows that page's table; the marks are
# 2 = confirmed by experiment, 1 = open, or not for physics to decide, 0 = closed by theorem.
WU_LI_CLAIMS = [
    ("Nonlocal correlation",
     "Bell's theorem: entangled pairs are correlated in a way no local account of each part explains", 2,
     "Confirmed. First test 1972; loophole-free tests 2015; Nobel Prize 2022"),
    ("Faster-than-light influence",
     "Such connections might carry influence, or information, faster than light", 0,
     "Closed. No signal can be sent this way; an attempt to build a signaling device led to the no-cloning "
     "theorem in 1982"),
    ("The participating observer",
     "We cannot observe without changing what we see, so there is no purely objective account", 1,
     "The measurement problem is open, but no mind is required: the surroundings record and select "
     "whether or not anyone looks"),
    ("One organic pattern",
     "Everything that seems separate is part of one all-encompassing pattern", 1,
     "True of the whole at most: if the universe's state is typical, almost no two things are entangled "
     "with each other"),
    ("Eastern parallels",
     "The new physics and Eastern thought speak of the world in similar terms", 1,
     "An analogy. Critics dispute the parallels, and none has been turned into a test"),
]
WU_LI_LEVELS = [(2, "confirmed by experiment"), (1, "open, or not for physics to decide"), (0, "closed by theorem")]


def verdict_mark(cx, cy, level, color):
    """A disc that is filled (confirmed), half filled (open) or empty and struck through (closed)."""
    ring = '<circle cx="%s" cy="%s" r="6.5" fill="%s" stroke="%s" stroke-width="1.5"/>' % (fmt(cx), fmt(cy), SURFACE, color)
    if level == 2:
        ring += '<circle cx="%s" cy="%s" r="6.5" fill="%s"/>' % (fmt(cx), fmt(cy), color)
    elif level == 1:
        ring += '<path d="M%s %sa6.5 6.5 0 0 0 0 13z" fill="%s"/>' % (fmt(cx), fmt(cy - 6.5), color)
    else:
        ring += rule(cx - 4.6, cy + 4.6, cx + 4.6, cy - 4.6, color, 1.5, cap="round")
    return ring


def fig_wu_li_claims():
    width = 760
    col_claim, col_mark, col_status = 172, 420, 442
    top, row_height = 132, 52
    color = SERIES[3]
    parts = []
    x = 24
    for level, label in WU_LI_LEVELS:
        parts.append(verdict_mark(x + 7, 84, level, color))
        parts.append(text(x + 20, 88, label, size=11.5, fill=INK_SECONDARY))
        x += 20 + text_width(label, 11.5) + 26
    for label, x in (("Claim", 24), ("What the book said, in brief", col_claim), ("Where it stands now", col_mark - 8)):
        parts.append(text(x, top - 12, label, size=11, fill=INK_MUTED))
    y = top
    for name, claim, level, status in WU_LI_CLAIMS:
        parts.append(rule(24, y, 736, y, GRID))
        block_n, bottom_n = paragraph(24, y + 22, name, size=12.5, max_width=136, fill=INK, weight="600", leading=16)
        block_a, bottom_a = paragraph(col_claim, y + 21, claim, size=11.5, max_width=226, fill=INK_SECONDARY)
        block_b, bottom_b = paragraph(col_status, y + 21, status, size=11.5, max_width=290, fill=INK)
        parts += [block_n, block_a, block_b, verdict_mark(col_mark, y + 18, level, color)]
        y = max(y + row_height, max(bottom_n, bottom_a, bottom_b) - 16 + 12)
    parts.append(rule(24, y, 736, y, GRID))
    block, bottom = paragraph(24, y + 24, "The book reported the first claim accurately and early. Later work turned the "
                              "second into theorems against it and left the other three where the book found them: "
                              "questions that the correlations alone do not answer.", size=11.5, max_width=700,
                              fill=INK_SECONDARY)
    parts.append(block)
    height = int(bottom + 4)
    words = {2: "confirmed by experiment", 1: "open, or not for physics to decide", 0: "closed by theorem"}
    return figure(width, height,
                  "Five claims of 1979, and where each stands",
                  "The Dancing Wu Li Masters against what has been measured and proved since.",
                  "\n".join(parts),
                  "A table of five claims from The Dancing Wu Li Masters, each with a mark for how it stands now. "
                  + " ".join("%s: %s. %s (%s)." % (name, claim, status, words[level])
                             for name, claim, level, status in WU_LI_CLAIMS)
                  + " One claim is confirmed by experiment, one is closed by theorem, and three are open or not for "
                    "physics to decide.")


FIGURES = {
    "kinetic-vs-coupled": fig_kinetic_vs_coupled,
    "free-fermion-growth": fig_free_fermion_growth,
    "sudden-death": fig_sudden_death,
    "dilution": fig_dilution,
    "squeezing-bell": fig_squeezing_bell,
    "parahydrogen": fig_parahydrogen,
    "timescales": fig_timescales,
    "linear-limits": fig_linear_limits,
    "period-doubling": fig_period_doubling,
    "bell-correlations": fig_bell_correlations,
    "regeneration": fig_regeneration,
    "beam-splitter": fig_beam_splitter,
    "monogamy-random": fig_monogamy_random,
    "pci": fig_pci,
    "correlation-ladder": fig_correlation_ladder,
    "ladder": fig_ladder,
    "four-families": fig_four_families,
    "create-carry-dilute": fig_create_carry_dilute,
    "gaussian-boundary": fig_gaussian_boundary,
    "six-requirements": fig_six_requirements,
    "six-requirements-narrow": fig_six_requirements_narrow,
    "six-ways": fig_six_ways,
    "unfolding": fig_unfolding,
    "argument-map": fig_argument_map,
    "argument-map-narrow": fig_argument_map_narrow,
    "unity-argument": fig_unity_argument,
    "unity-argument-narrow": fig_unity_argument_narrow,
    "microtubule-gap": fig_microtubule_gap,
    "hero": fig_hero,
    "hero-narrow": fig_hero_narrow,
    "constellation": fig_constellation,
    "thread": fig_thread,
    "solar-budget": fig_solar_budget,
    "strange-loop": fig_strange_loop,
    "wu-li-claims": fig_wu_li_claims,
}


COLOR = re.compile(r'#[0-9a-fA-F]{6}\b')


def adaptive(dark_svg, light_svg):
    """Merge the dark and the light drawing of one figure into a file that follows the reader's color scheme.

    The two drawings come from the same code with different color constants, so they are the same text apart
    from their colors. Each pair of colors (dark, light) that occurs becomes one custom property; the dark
    values are the defaults, a prefers-color-scheme query swaps in the light ones, and two empty marker
    elements let an address ending #es-light or #es-dark force either set.
    """
    rest_dark, rest_light = COLOR.split(dark_svg), COLOR.split(light_svg)
    if rest_dark != rest_light:
        raise ValueError("the dark and light drawings differ in more than their colors")
    for drawing in (dark_svg, light_svg):
        if re.search(r'rgba?\(|hsla?\(|#[0-9a-fA-F]{3}\b(?![0-9a-fA-F])', drawing):
            raise ValueError("a color is written in a form the merge does not handle")
    names = {}
    parts = [rest_dark[0]]
    for dark, light, rest in zip(COLOR.findall(dark_svg), COLOR.findall(light_svg), rest_dark[1:]):
        pair = (dark.lower(), light.lower())
        if pair not in names:
            names[pair] = "--c%d" % len(names)
        parts.append("var(%s)" % names[pair])
        parts.append(rest)
    merged = "".join(parts)

    def declare(index):
        return ";".join("%s:%s" % (name, pair[index]) for pair, name in names.items())

    style = ("<style>svg{%s}@media (prefers-color-scheme:light){svg{%s}}"
             "#es-light:target~*{%s}#es-dark:target~*{%s}</style>\n"
             '<g id="es-dark"/><g id="es-light"/>\n' % (declare(0), declare(1), declare(1), declare(0)))
    opening = merged.index(">") + 1
    while merged[opening] == "\n":
        opening += 1
    result = merged[:opening] + style + merged[opening:]

    # Putting either set of colors back must give the drawing it came from.
    for index, original in ((0, dark_svg), (1, light_svg)):
        restored = result.replace(style, "", 1)
        for pair, name in sorted(names.items(), key=lambda item: -len(item[1])):
            restored = restored.replace("var(%s)" % name, pair[index])
        if restored.lower() != original.lower():
            raise ValueError("the merged figure does not reproduce the %s drawing" % ("dark", "light")[index])
    return result


def main(argv):
    args = argv[1:]
    theme = "both"
    out = OUT
    if "--theme" in args:
        at = args.index("--theme")
        if at + 1 >= len(args) or args[at + 1] not in THEMES:
            print("--theme needs one of: %s" % ", ".join(THEMES))
            return 2
        theme = args[at + 1]
        del args[at:at + 2]
    if "--out" in args:
        at = args.index("--out")
        if at + 1 >= len(args):
            print("--out needs a directory")
            return 2
        out = pathlib.Path(args[at + 1]).resolve()
        del args[at:at + 2]
    wanted = args
    out.mkdir(parents=True, exist_ok=True)
    made = 0
    for name, build in FIGURES.items():
        if wanted and not any(w in name for w in wanted):
            continue
        if theme == "both":
            use_theme("dark")
            dark = build()
            use_theme("light")
            svg = adaptive(dark, build())
            use_theme(DEFAULT_THEME)
        else:
            use_theme(theme)
            svg = build()
        path = out / (name + ".svg")
        path.write_text(svg, encoding="utf-8")
        shown = path.relative_to(ROOT) if ROOT in path.parents else path
        print("wrote %s (%d bytes)" % (shown, len(svg)))
        made += 1
    if not made:
        print("no figure matched %s; available: %s" % (wanted, ", ".join(FIGURES)))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
