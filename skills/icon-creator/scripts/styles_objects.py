"""Object styles: clapper, ticket3d, denim3d.
The icon drawn as a real object. clapper, after skeuomorphic application icons: a clapperboard, its
hinged bar striped in black and in a gradient across three neighboring hues of the color, a black
slate held by screws, the emblem in white chalk, on a nearly square tile (a file has the tile's
top-right corner cut off and folded down in front of it, a drive a small light at the bottom
right). ticket3d and denim3d have their own outline and are rendered by Blender from 32 px
(emblem_3d.py render ticket3d | denim3d: _source/blender/ticket/, _source/blender/denim/): an
admission ticket (card of the color, a notch in each short side, a perforated stub, the emblem
printed in a deep tone) and a jeans back pocket (cloth dyed in the color, two rows of orange
stitches, copper rivets, the emblem embroidered in cream). At 24 px and below, and for an emblem
Blender cannot extrude (drawn with strokes), they are a flat drawing of the same object. A file
carries a small white page at its top right, a drive a small light at its bottom right.
Details are dropped at 24 px and below, where they would only blur.

folder_icons registers them with STYLES.update(make(globals())).
"""
import math

from styles_craft import placer, view_render

RATIO = 0.07          # corner radius as a share of the tile: the model icons are almost square


def make(ns: dict) -> dict:
    paint_mono, tone, rgba = ns["paint_mono"], ns["tone"], ns["rgba"]
    num, oklch, from_oklch = ns["num"], ns["oklch"], ns["from_oklch"]
    tile_margin, tile_shadow, hex_rgb = ns["tile_margin"], ns["tile_shadow"], ns["hex_rgb"]
    place = placer(ns)

    # ── helpers ───────────────────────────────────────────────────────────

    def box(n, room=None, ratio=RATIO):
        """The tile: 95 % of the cell (engine.tile_margin), unless a style asks for its own room."""
        if room is None:
            m = tile_margin(n)
        else:
            m = max(1, round(n * 0.0625)) if n <= 24 else n * room
        s = n - 2 * m
        return m, m, s, s * ratio

    def rounded(x, y, w, h, r):
        return (f"M{num(x + r)},{num(y)} H{num(x + w - r)} Q{num(x + w)},{num(y)} {num(x + w)},{num(y + r)} "
                f"V{num(y + h - r)} Q{num(x + w)},{num(y + h)} {num(x + w - r)},{num(y + h)} H{num(x + r)} "
                f"Q{num(x)},{num(y + h)} {num(x)},{num(y + h - r)} V{num(y + r)} Q{num(x)},{num(y)} {num(x + r)},{num(y)} Z")

    def stops(seq):
        return "".join(f'<stop offset="{num(o)}" stop-color="{c}"' + ("" if a is None else f' stop-opacity="{num(a)}"') + "/>"
                       for o, c, a in seq)

    def grad(ident, x1, y1, x2, y2, seq):
        """seq: (offset, color, opacity or None), in user space."""
        return (f'<linearGradient id="{ident}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}" '
                f'gradientUnits="userSpaceOnUse">{stops(seq)}</linearGradient>')

    def bbgrad(ident, seq, x2=1, y2=1):
        """A gradient across each painted shape's own box."""
        return f'<linearGradient id="{ident}" x1="0" y1="0" x2="{x2}" y2="{y2}">{stops(seq)}</linearGradient>'

    def radial(ident, cx, cy, r, seq):
        return (f'<radialGradient id="{ident}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" '
                f'gradientUnits="userSpaceOnUse">{stops(seq)}</radialGradient>')

    def put(d, n, shape, cx, cy, share):
        """The emblem centered on (cx, cy), its longer side `share` of the cell (for the tile's
        size); on a file it moves away from the folded corner."""
        x, y, s, _ = box(n)
        dx = -s * 0.035 if shape == "file" else 0
        return place(d, n, cx + dx, cy - dx, n * share * (s / (n * 0.89)))

    def fx(fid, n, body, prims, pad=0.25):
        """The body drawn through a filter whose region is the cell plus a margin."""
        return (f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="{num(-n * pad)}" y="{num(-n * pad)}" '
                f'width="{num(n * (1 + 2 * pad))}" height="{num(n * (1 + 2 * pad))}" '
                f'color-interpolation-filters="sRGB">{prims}</filter>', f'<g filter="url(#{fid})">{body}</g>')

    def drop(fid, body, n, dy, sd, opacity, color="#000000", dx=0.0):
        return fx(fid, n, body, f'<feDropShadow dx="{num(dx)}" dy="{num(dy)}" stdDeviation="{num(sd)}" '
                                f'flood-color="{color}" flood-opacity="{num(opacity)}"/>')

    def frame(n, i, shape, inner, flap="#FFFFFF", led="#FFFFFF", shadow=0.35, over="", ratio=RATIO):
        """The tile's content kept inside its outline (a file's with its corner cut off), the
        file's folded corner, the drive's light, `over` drawn past the outline, and a soft
        shadow under the whole from 32 px."""
        x, y, s, r = box(n, ratio=ratio)
        defs = f'<clipPath id="mft{i}"><path d="{rounded(x, y, s, s, r)}"/></clipPath>'
        body = inner
        extra = ""
        if shape == "file":
            f = s * 0.30
            if n <= 24:
                f = max(4, round(f))
            fx_, fy = x + s - f, y + f
            defs += (f'<clipPath id="mfk{i}"><path d="M{num(x - 1)},{num(y - 1)} H{num(fx_ - 1)} L{num(x + s + 1)},{num(fy + 1)} '
                     f'V{num(y + s + 1)} H{num(x - 1)} Z"/></clipPath>')
            body = f'<g clip-path="url(#mfk{i})">{body}</g>'
            rr = f * 0.22
            fp = (f'<path d="M{num(fx_)},{num(y)} L{num(x + s)},{num(fy)} H{num(fx_ + rr)} '
                  f'Q{num(fx_)},{num(fy)} {num(fx_)},{num(fy - rr)} Z" fill="{flap}"/>')
            if n >= 32:
                fd, fp = drop(f"mff{i}", fp, n, n / 96, n / 96, 0.40, dx=-n / 96)
                defs += fd
            extra += fp
        if shape == "drive":
            lx, ly = x + s - s * 0.15, y + s - s * 0.15
            if n <= 24:
                lx, ly = round(lx), round(ly)
                extra += f'<rect x="{lx - 2}" y="{ly - 2}" width="2" height="2" fill="{led}"/>'
            else:
                lr = s * 0.04
                defs += radial(f"mfl{i}", lx, ly, lr * 3.2, ((0, led, 0.65), (1, led, 0)))
                extra += (f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(lr * 3.2)}" fill="url(#mfl{i})"/>'
                          f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(lr)}" fill="{led}"/>')
        body = f'<g clip-path="url(#mft{i})">{body}</g>' + extra + over
        if n >= 32 and shadow:
            dy, sd = tile_shadow(n)
            fd, body = drop(f"mfs{i}", body, n, dy, sd, shadow)
            defs += fd
        return defs, body

    def fill_rect(n, fill, extra=""):
        return f'<rect x="-1" y="-1" width="{n + 2}" height="{n + 2}" fill="{fill}"{extra}/>'

    def border(n, color, w, ratio=RATIO):
        x, y, s, r = box(n, ratio=ratio)
        return f'<path d="{rounded(x + w / 2, y + w / 2, s - w, s - w, max(0.5, r - w / 2))}" fill="none" stroke="{color}" stroke-width="{num(w)}"/>'

    def hues(c, ident, x1, x2):
        """A gradient along x across three neighboring hues of the color, light to deep."""
        L0, C0, h0 = oklch(c)
        cc = C0 * 1.1
        return grad(ident, x1, 0, x2, 0, ((0, from_oklch(0.80, cc * 0.85, h0 - 40), None),
                                          (0.5, from_oklch(0.69, cc, h0), None),
                                          (1, from_oklch(0.58, cc, h0 + 40), None)))

    def screw(ident, cx, cy, rr, angle):
        g = bbgrad(ident, ((0, "#F6F7F8", None), (0.55, "#A2A7AD", None), (1, "#5C6168", None)))
        ux, uy = math.cos(angle) * rr * 0.62, math.sin(angle) * rr * 0.62
        return g, (f'<circle cx="{num(cx)}" cy="{num(cy)}" r="{num(rr)}" fill="url(#{ident})" stroke="#26282C" stroke-width="{num(rr * 0.14)}"/>'
                   f'<path d="M{num(cx - ux)},{num(cy - uy)} L{num(cx + ux)},{num(cy + uy)}" stroke="#3A3D42" '
                   f'stroke-width="{num(rr * 0.24)}" stroke-linecap="round"/>')

    # ── clapperboard ──────────────────────────────────────────────────────

    def style_clapper(n, c, d, i, shape="folder"):
        """A clapperboard: a hinged bar striped in black and in a gradient across three neighboring
        hues of the color, a black slate held by screws; the emblem in white chalk on the slate."""
        x, y, s, r = box(n)
        stripe = tone(c, L=0.68, chroma=1.1)
        chalk = "#F2F2EE"
        if n <= 24:
            bh = 3 if n <= 16 else (4 if n <= 20 else 5)
            d = put(d, n, shape, n / 2, n / 2 + (1 if n <= 20 else 2), 0.54)
            de, be = paint_mono(d, n, i, chalk)
            bar = "".join(f'<rect x="{x + k * 4 + (bh - 1 - j)}" y="{y + j}" width="2" height="1"/>'
                          for j in range(bh) for k in range(-1, n // 4 + 2))
            inner = (fill_rect(n, "#1E1F23") + f'<rect x="0" y="0" width="{n}" height="{y + bh}" fill="#0C0C0E"/>'
                     + f'<g fill="url(#mdh{i})">{bar}</g>' + be)
            fd, fb = frame(n, i, shape, inner, "#FFFFFF", stripe, 0)
            return hues(c, f"mdh{i}", x, x + s) + de + fd, fb
        bh, gl = s * 0.25, s * 0.028
        d = put(d, n, shape, n / 2, (y + bh + gl + y + s) / 2 - s * 0.01, 0.44)
        defs = grad(f"mda{i}", 0, y + bh, 0, y + s, ((0, "#2C2D32", None), (1, "#131417", None)))
        defs += grad(f"mdb{i}", 0, y, 0, y + bh, ((0, "#FFFFFF", 0.22), (0.5, "#FFFFFF", 0.05), (1, "#000000", 0.15)))
        inner = fill_rect(n, f"url(#mda{i})")
        inner += f'<rect x="-1" y="-1" width="{n + 2}" height="{num(y + bh + 1)}" fill="#0F0F12"/>'
        w, sl = s * 0.12, bh * 0.85
        x0 = x + s * 0.17
        stripes = ""
        k = 0
        while x0 + k * 2 * w < x + s + w:
            xs = x0 + k * 2 * w
            stripes += (f'<path d="M{num(xs)},{num(y + bh)} L{num(xs + w)},{num(y + bh)} L{num(xs + w + sl)},{num(y)} '
                        f'L{num(xs + sl)},{num(y)} Z"/>')
            k += 1
        defs += hues(c, f"mdh{i}", x0, x + s)
        inner += f'<g fill="url(#mdh{i})">{stripes}</g>'
        inner += f'<rect x="-1" y="-1" width="{n + 2}" height="{num(y + bh + 1)}" fill="url(#mdb{i})"/>'
        inner += f'<rect x="-1" y="{num(y + bh)}" width="{n + 2}" height="{num(gl)}" fill="#050506"/>'
        if n >= 48:
            g1, s1 = screw(f"mdc{i}", x + s * 0.085, y + bh / 2, s * 0.042, 0.7)
            defs += g1
            inner += s1
        if n >= 64:
            g2, s2 = screw(f"mdd{i}", x + s * 0.085, y + bh + gl + s * 0.075, s * 0.036, 2.1)
            defs += g2
            inner += s2
        if n >= 96:
            inner += (f'<path d="M{num(x + s * 0.30)},{num(y + s * 0.93)} H{num(x + s * 0.70)}" stroke="#FFFFFF" '
                      f'stroke-opacity="0.16" stroke-width="{num(n / 160)}"/>')
        defs += grad(f"mde{i}", 0, y + s * 0.35, 0, y + s * 0.9, ((0, "#FFFFFF", None), (1, "#D8D8D3", None)))
        de, be = paint_mono(d, n, i, f"url(#mde{i})")
        defs += de
        inner += be + border(n, "#4C4E55", max(1.0, n / 128))
        fd, fb = frame(n, i, shape, inner, "#E8E8E4", stripe, 0.35)
        return defs + fd, fb

    # ── objects with their own outline: ticket3d, denim3d ────────────────

    def marks(n, shape, led):
        """What tells a file (a small white page at the top right) and a drive (a light at the
        bottom right) from an application."""
        m = tile_margin(n)
        s = n - 2 * m
        if shape == "file":
            if n <= 24:
                x0 = n - m - 4
                return (f'<rect x="{x0}" y="{m}" width="4" height="5" fill="#FFFFFF"/>'
                        f'<rect x="{x0 + 3}" y="{m}" width="1" height="1" fill="#8E949B"/>')
            w, h, f = s * 0.22, s * 0.28, s * 0.09
            x0, y0 = m + s - w, m
            return (f'<path d="M{num(x0)},{num(y0)} H{num(x0 + w - f)} L{num(x0 + w)},{num(y0 + f)} V{num(y0 + h)} H{num(x0)} Z" '
                    f'fill="#FFFFFF" stroke="#30343A" stroke-opacity="0.45" stroke-width="{num(max(0.6, n / 200))}"/>'
                    f'<path d="M{num(x0 + w - f)},{num(y0)} V{num(y0 + f)} H{num(x0 + w)} Z" fill="#CBD0D6"/>')
        if shape == "drive":
            if n <= 24:
                return f'<rect x="{n - m - 3}" y="{n - m - 3}" width="2" height="2" fill="{led}"/>'
            return (f'<circle cx="{num(m + s * 0.88)}" cy="{num(m + s * 0.88)}" r="{num(s * 0.055)}" fill="{led}" '
                    f'stroke="#FFFFFF" stroke-width="{num(max(0.8, n / 128))}"/>')
        return ""

    def lifted(n, i, body, opacity=0.36):
        """The body over a soft shadow that stays inside the tile's margin, from 32 px."""
        if n < 32:
            return "", body
        dy, sd = tile_shadow(n)
        return fx(f"obs{i}", n, body, f'<feDropShadow dx="0" dy="{num(dy)}" stdDeviation="{num(sd)}" '
                                      f'flood-color="#000000" flood-opacity="{num(opacity)}"/>')

    def thing(n, i, shape, outline, inner, led):
        """A flat object: its content kept inside its outline, the file's or drive's mark, a shadow."""
        defs = f'<clipPath id="obc{i}"><path d="{outline}"/></clipPath>'
        fs, body = lifted(n, i, f'<g clip-path="url(#obc{i})">{inner}</g>' + marks(n, shape, led))
        return defs + fs, body

    def grain(key, n, seed, strength):
        """Fine light and dark specks over the whole cell."""
        out_defs, out_body = "", ""
        for k, (color, sd) in enumerate((("#FFFFFF", seed % 97), ("#000000", seed % 89 + 3))):
            r, g, b = (num(v) for v in hex_rgb(color))
            out_defs += (f'<filter id="obg{key}{k}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
                         f'<feTurbulence type="fractalNoise" baseFrequency="{num(0.9 * 256 / n / 2)}" numOctaves="2" seed="{sd}"/>'
                         f'<feColorMatrix type="matrix" values="0 0 0 0 {r}  0 0 0 0 {g}  0 0 0 0 {b}  '
                         f'0 0 0 {num(strength)} {num(-strength * 0.37)}"/></filter>')
            out_body += f'<rect width="{n}" height="{n}" filter="url(#obg{key}{k})"/>'
        return out_defs, out_body

    def seed_of(d):
        return sum(ord(ch) * (k + 1) for k, ch in enumerate(d.get("icon", "x")))

    def emblem_at(d, n, cx, cy, share):
        s = n - 2 * tile_margin(n)
        return place(d, n, cx, cy, n * share * (s / (n * 0.89)))

    def flat_ticket(n, c, d, i, shape="folder"):
        """An admission ticket: card of the color, a half-round notch in each short side, a stub torn
        along a row of perforations with its bars, a printed frame; the emblem in a deep tone."""
        m = tile_margin(n)
        s = n - 2 * m
        deep = tone(c, L=0.28, chroma=1.0)
        if n <= 24:
            pad = round(s * 0.14)
            d = emblem_at(d, n, n / 2, n / 2, 0.54)
            de, be = paint_mono(d, n, i, deep)
            fd, fb = thing(n, i, shape, rounded(m, m + pad, s, s - 2 * pad, 1.5), fill_rect(n, tone(c, L=0.74, chroma=0.95)) + be, deep)
            return de + fd, fb
        y0, y1 = m + s * 0.17, m + s * 0.83
        cy = (y0 + y1) / 2
        x0, x1 = m, m + s
        r, nr, q, px = s * 0.05, s * 0.075, s * 0.022, m + s * 0.74
        outline = (f"M{num(x0 + r)},{num(y0)} H{num(px - q)} A{num(q)},{num(q)} 0 0 0 {num(px + q)},{num(y0)} H{num(x1 - r)} "
                   f"Q{num(x1)},{num(y0)} {num(x1)},{num(y0 + r)} V{num(cy - nr)} A{num(nr)},{num(nr)} 0 0 0 {num(x1)},{num(cy + nr)} "
                   f"V{num(y1 - r)} Q{num(x1)},{num(y1)} {num(x1 - r)},{num(y1)} H{num(px + q)} A{num(q)},{num(q)} 0 0 0 {num(px - q)},{num(y1)} "
                   f"H{num(x0 + r)} Q{num(x0)},{num(y1)} {num(x0)},{num(y1 - r)} V{num(cy + nr)} A{num(nr)},{num(nr)} 0 0 0 {num(x0)},{num(cy - nr)} "
                   f"V{num(y0 + r)} Q{num(x0)},{num(y0)} {num(x0 + r)},{num(y0)} Z")
        defs = grad(f"oba{i}", 0, y0, 0, y1, ((0, tone(c, L=0.80, chroma=0.85), None), (1, tone(c, L=0.66, chroma=1.0), None)))
        lw = max(1.0, n / 170)
        inner = fill_rect(n, f"url(#oba{i})")
        inner += f'<rect x="{num(px)}" y="{num(y0)}" width="{num(x1 - px)}" height="{num(y1 - y0)}" fill="#FFFFFF" fill-opacity="0.16"/>'
        inner += (f'<path d="M{num(px)},{num(y0 + q * 1.6)} V{num(y1 - q * 1.6)}" stroke="{deep}" stroke-opacity="0.55" '
                  f'stroke-width="{num(lw)}" stroke-dasharray="{num(s * 0.022)} {num(s * 0.022)}"/>')
        if n >= 48:
            ins = s * 0.055
            inner += (f'<rect x="{num(x0 + nr + ins * 0.6)}" y="{num(y0 + ins)}" width="{num(px - x0 - nr - ins * 1.6)}" height="{num(y1 - y0 - 2 * ins)}" '
                      f'rx="{num(s * 0.02)}" fill="none" stroke="{deep}" stroke-opacity="0.55" stroke-width="{num(lw)}"/>')
            bars, bx = "", px + s * 0.055
            for bw in (0.014, 0.008, 0.02, 0.008, 0.014, 0.008):
                bars += f'<rect x="{num(bx)}" y="{num(cy - s * 0.17)}" width="{num(s * bw)}" height="{num(s * 0.34)}"/>'
                bx += s * (bw + 0.011)
            inner += f'<g fill="{deep}" fill-opacity="0.8">{bars}</g>'
        if n >= 64:
            gd, gb = grain(f"{i}t", n, seed_of(d), 0.30)
            defs += gd
            inner += gb
        d = emblem_at(d, n, (x0 + nr + px) / 2, cy, 0.36)
        de, be = paint_mono(d, n, i, deep)
        fd, fb = thing(n, i, shape, outline, inner + be, deep)
        return defs + de + fd, fb

    def flat_denim(n, c, d, i, shape="folder"):
        """A jeans back pocket: twill dyed in the color, worn paler at its center, a hem, two rows of
        orange stitches along its edge, a copper rivet at each top corner; the emblem in cream thread."""
        m = tile_margin(n)
        s = n - 2 * m

        def P(u, v):
            return f"{num(m + u * s)},{num(m + v * s)}"
        outline = (f"M{P(0.07, 0.03)} H{num(m + 0.93 * s)} Q{P(0.96, 0.03)} {P(0.96, 0.06)} L{P(0.94, 0.66)} Q{P(0.94, 0.70)} {P(0.90, 0.725)} "
                   f"L{P(0.54, 0.965)} Q{P(0.50, 0.99)} {P(0.46, 0.965)} L{P(0.10, 0.725)} Q{P(0.06, 0.70)} {P(0.06, 0.66)} "
                   f"L{P(0.04, 0.06)} Q{P(0.04, 0.03)} {P(0.07, 0.03)} Z")
        cx, cy = n / 2, m + s * 0.47
        cream = "#F6ECD6"
        d = emblem_at(d, n, cx, cy if n > 24 else n / 2 - 1, 0.50 if n <= 24 else 0.38)
        if n <= 24:
            de, be = paint_mono(d, n, i, cream)
            fd, fb = thing(n, i, shape, outline, fill_rect(n, tone(c, L=0.44, chroma=1.05)) + be, cream)
            return de + fd, fb
        defs = (grad(f"oda{i}", 0, m, 0, m + s, ((0, tone(c, L=0.50, chroma=1.0), None), (1, tone(c, L=0.36, chroma=1.05), None)))
                + radial(f"odb{i}", cx, cy, s * 0.42, ((0, "#FFFFFF", 0.20), (1, "#FFFFFF", 0))))
        inner = fill_rect(n, f"url(#oda{i})")
        if n >= 64:
            t = max(2.5, s / 62)
            defs += (f'<pattern id="odp{i}" patternUnits="userSpaceOnUse" width="{num(t)}" height="{num(t)}">'
                     f'<path d="M{num(-t * 0.25)},{num(t * 0.25)} L{num(t * 0.25)},{num(-t * 0.25)} M0,{num(t)} L{num(t)},0 '
                     f'M{num(t * 0.75)},{num(t * 1.25)} L{num(t * 1.25)},{num(t * 0.75)}" stroke="{tone(c, L=0.70, chroma=0.6)}" '
                     f'stroke-opacity="0.55" stroke-width="{num(t * 0.30)}"/></pattern>')
            gd, gb = grain(f"{i}d", n, seed_of(d), 0.40)
            defs += gd
            inner += fill_rect(n, f"url(#odp{i})") + gb
        inner += fill_rect(n, f"url(#odb{i})")
        hem = m + s * 0.135
        inner += (f'<rect x="0" y="0" width="{n}" height="{num(hem)}" fill="#000000" fill-opacity="0.13"/>'
                  f'<path d="M0,{num(hem)} H{n}" stroke="#000000" stroke-opacity="0.30" stroke-width="{num(max(1.0, n / 160))}"/>')
        thread, sw = "#EBA43C", max(1.0, n / 120)
        dash = f'{num(s * 0.034)} {num(s * 0.020)}'
        if n >= 48:
            for k in ((0.905, 0.855) if n >= 64 else (0.88,)):
                tr = f"translate({num(n / 2 * (1 - k))} {num((m + s * 0.50) * (1 - k))}) scale({k})"
                inner += (f'<path d="{outline}" transform="{tr}" fill="none" stroke="{thread}" stroke-width="{num(sw / k)}" '
                          f'stroke-dasharray="{dash}" stroke-linecap="round"/>')
            inner += (f'<path d="M{P(0.10, 0.095)} H{num(m + 0.90 * s)}" stroke="{thread}" stroke-width="{num(sw)}" '
                      f'stroke-dasharray="{dash}" stroke-linecap="round"/>')
            defs += (f'<radialGradient id="odr{i}" cx="0.35" cy="0.35" r="0.75"><stop offset="0" stop-color="#F7CE93"/>'
                     f'<stop offset="1" stop-color="#9A5A22"/></radialGradient>')
            for u in (0.115, 0.885):
                inner += (f'<circle cx="{num(m + u * s)}" cy="{num(m + 0.082 * s)}" r="{num(s * 0.030)}" fill="url(#odr{i})" '
                          f'stroke="#5A3413" stroke-width="{num(max(0.6, n / 256))}"/>')
        de, be = paint_mono(d, n, i, cream, shadow=("#000000", 0.45))
        fd, fb = thing(n, i, shape, outline, inner + be, cream)
        return defs + de + fd, fb

    def rendered(view, flat):
        """A style whose icons are Blender's picture of the object from 32 px (emblem_3d.py, the
        object spanning 95 % of it) and the flat drawing below, or where there is no picture."""
        def style(n, c, d, i, shape="folder"):
            uri = view_render(view, d.get("icon", ""), c) if n >= 32 else None
            if uri is None:
                return flat(n, c, d, i, shape)
            body = f'<image href="{uri}" x="0" y="0" width="{n}" height="{n}"/>' + marks(n, shape, tone(c, L=0.80, chroma=1.1))
            return lifted(n, i, body, 0.38)
        return style

    return {
        "clapper": ("clapperboard: bar striped in black and in a gradient across three hues of the color, "
                    "black slate with screws, chalk emblem", style_clapper),
        "ticket3d": ("admission ticket rendered in 3D by Blender from 32 px: card of the color, notches, "
                     "perforated stub, emblem printed in a deep tone", rendered("ticket", flat_ticket)),
        "denim3d": ("jeans back pocket rendered in 3D by Blender from 32 px: cloth dyed in the color, orange "
                    "stitches, copper rivets, emblem embroidered in cream", rendered("denim", flat_denim)),
    }
