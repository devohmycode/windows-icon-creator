"""Folder styles: fluentfold, pocket, dunes, bokeh.
The styles that draw an icon meant for a folder as a folder: folder_icons keeps the shape "folder"
for the styles listed in NAMES (FOLDER_STYLES) and turns it into a tile for every other one.
fluentfold is the Windows 11 folder: a back in a deep tone of the color, a front graded across two
neighboring hues, a black emblem. pocket is a glossy pocket: its front rises in a soft wave from
the left to the right, graded from a deep tone to a light one, under a gloss, with a white emblem.
dunes and bokeh carry a generated picture on the front: waves one in front of the other, from a
deep neighboring hue to a light tone of the color; discs of light out of focus on a dark tone
(blended as light: the browser renderer). Both take a white emblem.
The folder is folder_icons' GEOMETRY brought to the width of the tile (95 % of the cell,
engine.tile_margin) and carries the emblem's folder drawing; applications, files and drives get
the same front on a tile: a file has its top-right corner folded down, a drive a small light at the
bottom right. Hairlines, gloss and shadow are dropped at 24 px and below.

folder_icons registers them with STYLES.update(make(globals())).
"""
import math

from styles_craft import _hash, placer

NAMES = ("fluentfold", "pocket", "dunes", "bokeh")


def make(ns: dict) -> dict:
    paint_mono, num, oklch, from_oklch = ns["paint_mono"], ns["num"], ns["oklch"], ns["from_oklch"]
    GEOMETRY, back_path, rounded_rect = ns["GEOMETRY"], ns["back_path"], ns["rounded_rect"]
    tile_margin, tile_shadow = ns["tile_margin"], ns["tile_shadow"]
    place = placer(ns)

    # ── helpers ───────────────────────────────────────────────────────────

    def hue(c, dh, L, chroma=1.0):
        """The color turned dh degrees of hue, at lightness L."""
        _, C0, h0 = oklch(c)
        return from_oklch(L, C0 * chroma, h0 + dh)

    def grad(ident, x1, y1, x2, y2, seq):
        """seq: (offset, color, opacity or None), in user space."""
        s = "".join(f'<stop offset="{num(o)}" stop-color="{c}"' + ("" if a is None else f' stop-opacity="{num(a)}"') + "/>"
                    for o, c, a in seq)
        return (f'<linearGradient id="{ident}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}" '
                f'gradientUnits="userSpaceOnUse">{s}</linearGradient>')

    def radial(ident, cx, cy, r, seq):
        s = "".join(f'<stop offset="{num(o)}" stop-color="{c}"/>' for o, c in seq)
        return (f'<radialGradient id="{ident}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" '
                f'gradientUnits="userSpaceOnUse">{s}</radialGradient>')

    def back_of(i, c, top, bottom, dh=0):
        """(defs, fill) of a folder's back: the color from a mid tone at the top to a deeper one."""
        return (f'<linearGradient id="fbk{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{hue(c, dh - 6, top)}"/>'
                f'<stop offset="1" stop-color="{hue(c, dh + 8, bottom)}"/></linearGradient>', f"url(#fbk{i})")

    def seed_of(d):
        """A number that stays the same for an icon, to scatter a texture's parts."""
        return sum(ord(ch) * (k + 1) for k, ch in enumerate(d.get("icon", "x")))

    def white(n, c, opacity):
        return lambda dd, key: paint_mono(dd, n, key, "#FFFFFF", shadow=(hue(c, 0, 0.18), opacity))

    def drop(fid, body, n, opacity):
        """A soft shadow that stays inside the tile's margin."""
        dy, sd = tile_shadow(n)
        pad = n * 0.25
        return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="{num(-pad)}" y="{num(-pad)}" '
                f'width="{num(n + 2 * pad)}" height="{num(n + 2 * pad)}" color-interpolation-filters="sRGB">'
                f'<feDropShadow dx="0" dy="{num(dy)}" stdDeviation="{num(sd)}" flood-color="#000000" '
                f'flood-opacity="{num(opacity)}"/></filter>', f'<g filter="url(#{fid})">{body}</g>')

    def rounded(x, y, w, h, r):
        return (f"M{num(x + r)},{num(y)} H{num(x + w - r)} Q{num(x + w)},{num(y)} {num(x + w)},{num(y + r)} "
                f"V{num(y + h - r)} Q{num(x + w)},{num(y + h)} {num(x + w - r)},{num(y + h)} H{num(x + r)} "
                f"Q{num(x)},{num(y + h)} {num(x)},{num(y + h - r)} V{num(y + r)} Q{num(x)},{num(y)} {num(x + r)},{num(y)} Z")

    def fill_box(x0, y0, x1, y1, fill):
        return f'<rect x="{num(x0 - 1)}" y="{num(y0 - 1)}" width="{num(x1 - x0 + 2)}" height="{num(y1 - y0 + 2)}" fill="{fill}"/>'

    def folder_geo(n):
        """folder_icons' GEOMETRY row with the folder as wide as the tile; the tab's slope keeps its
        place along the width (on whole pixels up to 48 px)."""
        l0, r0, tab_top, back_top, front_top, bottom, a, b, rad, last = GEOMETRY[n]
        m = tile_margin(n)
        k = (n - 2 * m) / (r0 - l0)
        a, b = m + (a - l0) * k, m + (b - l0) * k
        if n <= 48:
            a, b = round(a), round(b)
        return m, n - m, tab_top, back_top, front_top, bottom, a, b, rad, last

    def tile(n, i, shape, inner, flap, led, shadow):
        """The tile's content kept inside its outline, a file's folded corner, a drive's light."""
        m = tile_margin(n)
        s = n - 2 * m
        defs = f'<clipPath id="fot{i}"><path d="{rounded(m, m, s, s, s * 0.22)}"/></clipPath>'
        body, extra = inner, ""
        if shape == "file":
            f = max(4, round(s * 0.30)) if n <= 24 else s * 0.30
            fx, fy = m + s - f, m + f
            defs += (f'<clipPath id="fok{i}"><path d="M{num(m - 1)},{num(m - 1)} H{num(fx - 1)} L{num(m + s + 1)},{num(fy + 1)} '
                     f'V{num(m + s + 1)} H{num(m - 1)} Z"/></clipPath>')
            body = f'<g clip-path="url(#fok{i})">{body}</g>'
            rr = f * 0.22
            extra += (f'<path d="M{num(fx)},{num(m)} L{num(m + s)},{num(fy)} H{num(fx + rr)} '
                      f'Q{num(fx)},{num(fy)} {num(fx)},{num(fy - rr)} Z" fill="{flap}"/>')
        if shape == "drive":
            lx, ly = m + s * 0.85, m + s * 0.85
            if n <= 24:
                extra += f'<rect x="{round(lx) - 2}" y="{round(ly) - 2}" width="2" height="2" fill="{led}"/>'
            else:
                extra += f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(s * 0.04)}" fill="{led}"/>'
        body = f'<g clip-path="url(#fot{i})">{body}</g>' + extra
        if n >= 32 and shadow:
            fd, body = drop(f"fos{i}", body, n, shadow)
            defs += fd
        return defs, body

    def draw(n, i, shape, d, back, front, emblem, flap, led, front_path=None, shadow=0.3):
        """A folder: `back` = (defs, fill) of the back and its tab, front(x0, y0, x1, y1, key) ->
        (defs, body) painted inside the front's outline (front_path(geo) replaces the rounded
        rectangle), emblem(d, key) -> (defs, body). The other shapes: a tile painted by the same
        front, the emblem at its center."""
        if shape == "folder":
            geo = folder_geo(n)
            l, r, _, _, front_top, bottom, _, _, rad, _ = geo
            bd, bfill = back
            fd, fb = front(l, front_top, r, bottom, f"{i}f")
            outline = front_path(geo) if front_path else rounded_rect(l, front_top, r, bottom, rad, rad)
            defs = bd + fd + f'<clipPath id="foc{i}"><path d="{outline}"/></clipPath>'
            body = f'<path d="{back_path(n, geo=geo)}" fill="{bfill}"/><g clip-path="url(#foc{i})">{fb}</g>'
            if n >= 32 and shadow:
                fs, body = drop(f"fos{i}", body, n, shadow)
                defs += fs
            ed, eb = emblem(d, f"{i}e")
            return defs + ed, body + eb
        m = tile_margin(n)
        s = n - 2 * m
        dx = -s * 0.035 if shape == "file" else 0
        d = place(d, n, n / 2 + dx, n / 2 - dx, n * 0.54 * (s / (n * 0.89)))
        fd, fb = front(m, m, m + s, m + s, f"{i}f")
        ed, eb = emblem(d, f"{i}e")
        td, tb = tile(n, i, shape, fb + eb, flap, led, shadow)
        return fd + ed + td, tb

    # ── fluentfold ────────────────────────────────────────────────────────

    def style_fluentfold(n, c, d, i, shape="folder"):
        """Windows 11 folder: the back in a deep tone of the color, the front graded across two
        neighboring hues from light at the top left to deep at the bottom right, a hairline of light
        along its top; the emblem in black."""
        light, deep = hue(c, -12, 0.76, 1.05), hue(c, 14, 0.60, 1.1)
        back = (grad(f"fba{i}", 0, 0, 0, n, ((0, hue(c, -6, 0.58), None), (1, hue(c, 8, 0.48), None))), f"url(#fba{i})")

        def front(x0, y0, x1, y1, key):
            g = grad(f"ffa{key}", x0, y0, x1, y1, ((0, light, None), (1, deep, None)))
            body = fill_box(x0, y0, x1, y1, f"url(#ffa{key})")
            if n >= 32:
                body += (f'<rect x="{num(x0)}" y="{num(y0)}" width="{num(x1 - x0)}" height="{num(max(1.0, n / 128))}" '
                         f'fill="#FFFFFF" fill-opacity="0.35"/>')
            return g, body
        return draw(n, i, shape, d, back, front, lambda dd, key: paint_mono(dd, n, key, "#141414"), light, "#FFFFFF")

    # ── pocket ────────────────────────────────────────────────────────────

    def style_pocket(n, c, d, i, shape="folder"):
        """A glossy pocket: the back in a light tone of the color, the front rising in a soft wave
        from the left to the right, graded from a deep tone at the bottom left to a light one at the
        top right, a gloss across its top; a white emblem with a soft shadow."""
        light, deep = hue(c, -10, 0.76, 1.0), hue(c, 12, 0.46, 1.15)
        back = (grad(f"fbb{i}", 0, 0, n, n, ((0, hue(c, -14, 0.84, 0.75), None), (1, hue(c, 0, 0.66, 1.0), None))), f"url(#fbb{i})")

        def front(x0, y0, x1, y1, key):
            h = y1 - y0
            g = grad(f"ffb{key}", x0, y1, x1, y0 - h * 0.2, ((0, deep, None), (1, light, None)))
            body = fill_box(x0, y0 - h * 0.2, x1, y1, f"url(#ffb{key})")
            if n >= 32:
                g += grad(f"ffg{key}", 0, y0 - h * 0.1, 0, y0 + h * 0.45, ((0, "#FFFFFF", 0.32), (1, "#FFFFFF", 0)))
                body += fill_box(x0, y0 - h * 0.2, x1, y1, f"url(#ffg{key})")
            return g, body

        def wave(geo):
            l, r, _, back_top, front_top, bottom, _, _, rad, _ = geo
            if n <= 24:
                return rounded_rect(l, front_top, r, bottom, rad, rad)
            h, w = bottom - front_top, r - l
            low, high = front_top + h * 0.14, max(back_top + n * 0.015, front_top - h * 0.12)
            xa, xb = l + w * 0.30, l + w * 0.56
            xm = (xa + xb) / 2
            return (f"M{num(l)},{num(low + rad)} Q{num(l)},{num(low)} {num(l + rad)},{num(low)} H{num(xa)} "
                    f"C{num(xm)},{num(low)} {num(xm)},{num(high)} {num(xb)},{num(high)} H{num(r - rad)} "
                    f"Q{num(r)},{num(high)} {num(r)},{num(high + rad)} V{num(bottom - rad)} "
                    f"Q{num(r)},{num(bottom)} {num(r - rad)},{num(bottom)} H{num(l + rad)} "
                    f"Q{num(l)},{num(bottom)} {num(l)},{num(bottom - rad)} Z")

        def emblem(dd, key):
            return paint_mono(dd, n, key, "#FFFFFF", shadow=(hue(c, 0, 0.25), 0.35))
        return draw(n, i, shape, d, back, front, emblem, light, "#FFFFFF", front_path=wave)

    # ── dunes ─────────────────────────────────────────────────────────────

    def style_dunes(n, c, d, i, shape="folder"):
        """Layered waves: a night tone of the color, then four waves one in front of the other (two
        below 48 px, a flat band at 24 px and below), from a deep neighboring hue at the back to a
        light tone of the color at the front; a white emblem."""
        seed = seed_of(d)

        def front(x0, y0, x1, y1, key):
            w, h = x1 - x0, y1 - y0
            g = grad(f"ffd{key}", 0, y0, 0, y1, ((0, hue(c, 30, 0.26, 0.9), None), (1, hue(c, 10, 0.18, 0.9), None)))
            body = fill_box(x0, y0, x1, y1, f"url(#ffd{key})")
            if n <= 24:
                band = max(2, round(h * 0.38))
                return g, body + (f'<rect x="{num(x0 - 1)}" y="{num(y1 - band)}" width="{num(w + 2)}" height="{num(band + 1)}" '
                                  f'fill="{hue(c, 0, 0.60, 1.15)}"/>')
            layers = ((0.30, 55, 0.36), (0.46, 35, 0.46), (0.62, 12, 0.57), (0.78, -12, 0.68)) if n >= 48 else ((0.40, 40, 0.42), (0.68, 0, 0.60))
            for k, (level, dh, L) in enumerate(layers):
                amp, freq, phase = h * (0.07 + 0.04 * _hash(seed, k, 1)), 0.8 + 0.7 * _hash(seed, k, 2), 6.28 * _hash(seed, k, 3)
                pts = " ".join(f"L{num(x0 + w * t / 24)},{num(y0 + h * level + amp * math.sin(freq * 6.28 * t / 24 + phase))}" for t in range(25))
                body += f'<path d="M{num(x0 - 1)},{num(y1 + 1)} {pts} L{num(x1 + 1)},{num(y1 + 1)} Z" fill="{hue(c, dh, L, 1.2)}"/>'
            return g, body
        return draw(n, i, shape, d, back_of(i, c, 0.50, 0.36, 20), front, white(n, c, 0.5), hue(c, -10, 0.80, 0.7), "#FFFFFF")

    # ── bokeh ─────────────────────────────────────────────────────────────

    def style_bokeh(n, c, d, i, shape="folder"):
        """Lights out of focus: a dark tone of the color, a dozen translucent discs of light in
        neighboring hues (six below 64 px, none at 24 px and below), each with a brighter rim,
        blended as light, a few sparks from 64 px; a white emblem."""
        seed = seed_of(d)

        def front(x0, y0, x1, y1, key):
            w, h = x1 - x0, y1 - y0
            g = radial(f"ffo{key}", x0 + w * 0.5, y0 + h * 0.55, w * 0.75, ((0, hue(c, 0, 0.34, 1.0)), (1, hue(c, 25, 0.14, 0.9))))
            body = fill_box(x0, y0, x1, y1, f"url(#ffo{key})")
            if n <= 24:
                return g, body
            discs = ""
            for k in range(12 if n >= 64 else 6):
                cx, cy = x0 + w * _hash(seed, k, 1), y0 + h * _hash(seed, k, 2)
                rr = w * (0.06 + 0.13 * _hash(seed, k, 3))
                col = hue(c, (_hash(seed, k, 4) - 0.5) * 130, 0.72 + 0.14 * _hash(seed, k, 5), 1.3)
                op = 0.22 + 0.30 * _hash(seed, k, 6)
                discs += (f'<circle cx="{num(cx)}" cy="{num(cy)}" r="{num(rr)}" fill="{col}" fill-opacity="{num(op)}" '
                          f'stroke="{col}" stroke-opacity="{num(min(1, op + 0.3))}" stroke-width="{num(max(0.6, n / 200))}"/>')
            g += f'<filter id="ffp{key}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{num(n * 0.006)}"/></filter>'
            body += f'<g filter="url(#ffp{key})" style="mix-blend-mode:screen">{discs}</g>'
            if n >= 64:
                body += "".join(f'<circle cx="{num(x0 + w * _hash(seed, k, 7))}" cy="{num(y0 + h * _hash(seed, k, 8))}" '
                                f'r="{num(n * 0.006)}" fill="#FFFFFF" fill-opacity="0.8"/>' for k in range(7))
            return g, body
        return draw(n, i, shape, d, back_of(i, c, 0.46, 0.32), front, white(n, c, 0.6), hue(c, 0, 0.70), "#FFFFFF")

    return {
        "fluentfold": ("Windows 11 folder: deep back, front graded across two neighboring hues, black emblem; "
                       "folders keep their folder shape", style_fluentfold),
        "pocket": ("glossy pocket: front rising in a wave, graded from deep to light, white emblem; "
                   "folders keep their folder shape", style_pocket),
        "dunes": ("layered waves from a deep neighboring hue to a light tone of the color, white emblem; "
                  "folders keep their folder shape", style_dunes),
        "bokeh": ("lights out of focus: translucent discs in neighboring hues on a dark tone, white emblem; "
                  "folders keep their folder shape", style_bokeh),
    }
