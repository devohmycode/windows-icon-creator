"""Advanced styles: liquidglass, mica, vitrail, dotmatrix, neumorph, neumorphnight, origami, aurora,
comic, marble, watercolor, carbon, glitch, synthwave, sketch, guilloche, pcb, and onyx and sapphire
(the looks of two application icons: a black satin tile with a silver emblem; a sapphire-blue tile
with a frosted glass emblem and an orbit).
Materials that rely on what the flat styles do not use: partial transparency (liquidglass, mica),
generated textures and cells (mica's grain, vitrail's Voronoi glass, marble's veins, carbon's weave,
watercolor's wash), a dot grid lit through the emblem (dotmatrix), double soft shadows (neumorph),
faceted folds (origami), line work (sketch's hatching, guilloche's rosettes, pcb's traces) and
light effects (aurora, glitch, synthwave), with comic's dot screen.
Every icon is a rounded tile; folders and applications are the tile alone, a file has the tile's
top-right corner cut off and folded down in front of it, a drive a small light at the bottom
right. Effects are added from 32 px and dropped below, where they would only blur.

folder_icons registers them with STYLES.update(make(globals())).
"""
import math

from styles_craft import _hash, placer

EMBLEM = 0.56               # the emblem's longer side, as a share of the cell
NEUMORPH_BG = {"neumorph": "#E9DFCF", "neumorphnight": "#232323"}   # the desktop, the dark Explorer
DOT_PITCH = {32: 2, 40: 2, 48: 3, 64: 3, 96: 4, 256: 10}


def make(ns: dict) -> dict:
    paint_mono, tone, mix, rgba = ns["paint_mono"], ns["tone"], ns["mix"], ns["rgba"]
    filtered, num, pixel_box = ns["filtered"], ns["num"], ns["pixel_box"]
    oklch, from_oklch = ns["oklch"], ns["from_oklch"]
    tile_margin, tile_shadow = ns["tile_margin"], ns["tile_shadow"]
    place = placer(ns)

    def box(n, room=None, ratio=0.24):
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

    def grad(ident, x1, y1, x2, y2, stops):
        """stops: (offset, color, opacity or None)."""
        s = "".join(f'<stop offset="{num(o)}" stop-color="{c}"' + ("" if a is None else f' stop-opacity="{num(a)}"') + "/>"
                    for o, c, a in stops)
        return (f'<linearGradient id="{ident}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}" '
                f'gradientUnits="userSpaceOnUse">{s}</linearGradient>')

    def radial(ident, cx, cy, r, stops):
        s = "".join(f'<stop offset="{num(o)}" stop-color="{c}" stop-opacity="{num(a)}"/>' for o, c, a in stops)
        return (f'<radialGradient id="{ident}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" '
                f'gradientUnits="userSpaceOnUse">{s}</radialGradient>')

    def emblem(d, n, shape, share=EMBLEM, room=None):
        x, y, s, _ = box(n, room)
        dx = -s * 0.035 if shape == "file" else 0
        return place(d, n, n / 2 + dx, n / 2 - dx, n * share * (s / (n * 0.89)))

    def mask_of(d, n, key):
        de, _ = paint_mono(d, n, key, "#FFFFFF")
        return de, f"embm{key}"

    def drop(fid, body, n, dy, sd, opacity, color="#000000", dx=0.0):
        return filtered(fid, body, f'<feDropShadow dx="{num(dx)}" dy="{num(dy)}" stdDeviation="{num(sd)}" '
                                   f'flood-color="{color}" flood-opacity="{num(opacity)}"/>', "150%")

    def frame(n, i, shape, inner, flap="#FFFFFF", led="#FFFFFF", shadow=0.35, room=None, outer=None, ratio=0.24):
        """The tile's content kept inside its outline (a file's with its corner cut off), the
        file's folded corner, the drive's light, and a soft shadow under the whole from 32 px.
        outer: a filter to draw the whole through instead of the shadow, (defs maker)."""
        x, y, s, r = box(n, room, ratio)
        defs = f'<clipPath id="avt{i}"><path d="{rounded(x, y, s, s, r)}"/></clipPath>'
        body = inner
        extra = ""
        if shape == "file":
            f = s * 0.30
            if n <= 24:
                f = max(4, round(f))
            fx, fy = x + s - f, y + f
            defs += (f'<clipPath id="avk{i}"><path d="M{num(x - 1)},{num(y - 1)} H{num(fx - 1)} L{num(x + s + 1)},{num(fy + 1)} '
                     f'V{num(y + s + 1)} H{num(x - 1)} Z"/></clipPath>')
            body = f'<g clip-path="url(#avk{i})">{body}</g>'
            rr = f * 0.22
            fp = (f'<path d="M{num(fx)},{num(y)} L{num(x + s)},{num(fy)} H{num(fx + rr)} '
                  f'Q{num(fx)},{num(fy)} {num(fx)},{num(fy - rr)} Z" fill="{flap}"/>')
            if n >= 32:
                fd, fp = drop(f"avf{i}", fp, n, n / 96, n / 96, 0.40, dx=-n / 96)
                defs += fd
            extra += fp
        if shape == "drive":
            lx, ly = x + s - s * 0.15, y + s - s * 0.15
            if n <= 24:
                lx, ly = round(lx), round(ly)
                extra += f'<rect x="{lx - 2}" y="{ly - 2}" width="2" height="2" fill="{led}"/>'
            else:
                lr = s * 0.04
                defs += radial(f"avl{i}", lx, ly, lr * 3.2, ((0, led, 0.65), (1, led, 0)))
                extra += (f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(lr * 3.2)}" fill="url(#avl{i})"/>'
                          f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(lr)}" fill="{led}"/>')
        body = f'<g clip-path="url(#avt{i})">{body}</g>' + extra
        if outer:
            fd, body = outer(body)
            defs += fd
        elif n >= 32 and shadow:
            dy, sd = tile_shadow(n)
            fd, body = drop(f"avs{i}", body, n, dy, sd, shadow)
            defs += fd
        return defs, body

    def fill_rect(n, fill, extra=""):
        return f'<rect x="-1" y="-1" width="{n + 2}" height="{n + 2}" fill="{fill}"{extra}/>'

    # ── liquidglass ───────────────────────────────────────────────────────

    def style_liquidglass(n, c, d, i, shape="folder"):
        """Thick tinted glass, as iOS 26 draws it: the body of the color partly transparent (the
        background shows through, more at the top), a bright rim lit at the top left, a specular
        sheen across the top, the white emblem floating inside with colored fringes where the
        glass bends the light."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        if n <= 24:
            defs = grad(f"avg{i}", 0, y, 0, y + s, ((0, tone(c, L=0.70, chroma=1.1), None), (1, tone(c, L=0.52, chroma=1.1), None)))
            de, be = paint_mono(d, n, i, "#FFFFFF")
            fd, fb = frame(n, i, shape, fill_rect(n, f"url(#avg{i})") + be, tone(c, L=0.88, chroma=0.5), "#FFFFFF")
            return defs + de + fd, fb
        e = max(1.0, n * 0.02)
        defs = grad(f"avg{i}", 0, y, 0, y + s, ((0, tone(c, L=0.80, chroma=1.0), 0.50), (0.55, tone(c, L=0.62, chroma=1.15), 0.68),
                                               (1, tone(c, L=0.46, chroma=1.2), 0.86)))
        defs += grad(f"avr{i}", x, y, x + s, y + s, ((0, "#FFFFFF", 0.95), (0.35, "#FFFFFF", 0.15), (0.65, "#FFFFFF", 0.05),
                                                     (1, "#FFFFFF", 0.55)))
        defs += grad(f"avh{i}", 0, y, 0, y + s * 0.42, ((0, "#FFFFFF", 0.55), (1, "#FFFFFF", 0)))
        inner = fill_rect(n, f"url(#avg{i})")
        # light gathered at the bottom, as in a thick lens
        defs += radial(f"avb{i}", n / 2, y + s * 1.05, s * 0.55, ((0, tone(c, L=0.92, chroma=0.7), 0.55), (1, tone(c, L=0.92), 0)))
        inner += fill_rect(n, f"url(#avb{i})")
        if n >= 48:
            inner += (f'<path d="M{num(x + s * 0.10)},{num(y + s * 0.30)} Q{num(n / 2)},{num(y + s * 0.18)} {num(x + s * 0.90)},{num(y + s * 0.30)} '
                      f'V{num(y + s * 0.08)} Q{num(n / 2)},{num(y - s * 0.02)} {num(x + s * 0.10)},{num(y + s * 0.08)} Z" fill="url(#avh{i})"/>')
        o = n * 0.012
        parts = ""
        if n >= 48 and not d["pixel"]:
            dc, bc = paint_mono(d, n, f"{i}c", "#7FE8FF")
            dm, bm = paint_mono(d, n, f"{i}m", "#FF8AD8")
            defs += dc + dm
            parts += (f'<g transform="translate({num(-o)} 0)" opacity="0.55">{bc}</g>'
                      f'<g transform="translate({num(o)} 0)" opacity="0.55">{bm}</g>')
        de, be = paint_mono(d, n, i, "#FFFFFF")
        fe, emb = drop(f"ave{i}", parts + be, n, n * 0.03, n * 0.03, 0.35, tone(c, L=0.25))
        inner += emb
        inner += f'<path d="{rounded(x + e / 2, y + e / 2, s - e, s - e, r - e / 2)}" fill="none" stroke="url(#avr{i})" stroke-width="{num(e)}"/>'
        fd, fb = frame(n, i, shape, inner, rgba("#FFFFFF", 0.80), "#FFFFFF", 0.30)
        return defs + de + fe + fd, fb

    # ── mica ──────────────────────────────────────────────────────────────

    def style_mica(n, c, d, i, shape="folder"):
        """Windows 11's acrylic: a dark frosted tile tinted with the color, slightly transparent,
        a fine grain, a glow of the color at the top left, a hairline of light along the top,
        the emblem in a bright tone of the color."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        base = mix(tone(c, L=0.30, chroma=0.55), "#202020", 0.35)
        ink = tone(c, L=0.80, chroma=1.25)
        if n <= 24:
            de, be = paint_mono(d, n, i, ink)
            fd, fb = frame(n, i, shape, fill_rect(n, base) + be, tone(c, L=0.55, chroma=0.8), ink)
            return de + fd, fb
        defs = radial(f"avg{i}", x + s * 0.18, y + s * 0.12, s * 0.95, ((0, tone(c, L=0.55, chroma=1.1), 0.55), (1, tone(c, L=0.40), 0)))
        inner = fill_rect(n, base, ' fill-opacity="0.84"') + fill_rect(n, f"url(#avg{i})")
        if n >= 48:
            k = 256 / n
            defs += (f'<filter id="avn{i}" x="0" y="0" width="100%" height="100%">'
                     f'<feTurbulence type="fractalNoise" baseFrequency="{num(0.9 * min(1.0, k / 2.5))}" numOctaves="2" seed="7"/>'
                     f'<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0.30 0 0 0 -0.10"/></filter>')
            inner += f'<rect width="{n}" height="{n}" filter="url(#avn{i})" opacity="0.9"/>'
        e = max(1.0, n / 128)
        defs += grad(f"avr{i}", 0, y, 0, y + s * 0.5, ((0, "#FFFFFF", 0.38), (1, "#FFFFFF", 0.04)))
        inner += f'<path d="{rounded(x + e / 2, y + e / 2, s - e, s - e, r - e / 2)}" fill="none" stroke="url(#avr{i})" stroke-width="{num(e)}"/>'
        de, be = paint_mono(d, n, i, ink, glow=(ink, 0.35))
        fe, be = drop(f"ave{i}", be, n, n * 0.012, n * 0.016, 0.40)
        inner += be
        fd, fb = frame(n, i, shape, inner, tone(c, L=0.62, chroma=0.8), ink, 0.35)
        return defs + de + fe + fd, fb

    # ── vitrail ───────────────────────────────────────────────────────────

    def voronoi(seed, count):
        """Cells of `count` points scattered over the unit square (repeatable for a seed): a list
        of polygons, each a list of (x, y)."""
        pts = []
        cols = max(2, round(math.sqrt(count)))
        for k in range(count):
            gx, gy = k % cols, k // cols
            rows = math.ceil(count / cols)
            pts.append(((gx + 0.15 + 0.7 * _hash(seed, k, 1)) / cols, (gy + 0.15 + 0.7 * _hash(seed, k, 2)) / rows))
        cells = []
        for a, (px, py) in enumerate(pts):
            poly = [(0, 0), (1, 0), (1, 1), (0, 1)]
            for b, (qx, qy) in enumerate(pts):
                if a == b:
                    continue
                mx, my, nx, ny = (px + qx) / 2, (py + qy) / 2, qx - px, qy - py
                out = []
                for j in range(len(poly)):
                    p1, p2 = poly[j], poly[(j + 1) % len(poly)]
                    s1 = (p1[0] - mx) * nx + (p1[1] - my) * ny
                    s2 = (p2[0] - mx) * nx + (p2[1] - my) * ny
                    if s1 <= 0:
                        out.append(p1)
                    if (s1 <= 0) != (s2 <= 0):
                        t = s1 / (s1 - s2)
                        out.append((p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t))
                poly = out
                if not poly:
                    break
            cells.append(poly)
        return cells

    def style_vitrail(n, c, d, i, shape="folder"):
        """Stained glass: the tile cut into pieces of glass in shades of the color, the emblem in
        pale amber glass, everything held by black lead (the pieces' joints, a ring around the
        emblem and its holes, the tile's border); light coming through, brighter at the center."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        lead = "#1B1917"
        L0, C0, H0 = oklch(tone(c, chroma=1.0))
        amber = from_oklch(0.90, 0.07, 85)
        if n <= 24:
            de, be = paint_mono(d, n, i, amber)
            inner = fill_rect(n, tone(c, L=0.50, chroma=1.15)) + be
            inner += f'<path d="{rounded(x + 0.5, y + 0.5, s - 1, s - 1, r)}" fill="none" stroke="{lead}" stroke-width="1"/>'
            fd, fb = frame(n, i, shape, inner, from_oklch(0.80, 0.06, 85), amber)
            return de + fd, fb
        seed = sum(ord(ch) * (k + 1) for k, ch in enumerate(d.get("icon", "x")))
        cells = voronoi(seed, 14 if n >= 64 else 8)
        w = max(1.0, n * (0.022 if n >= 64 else 0.035))

        def poly_path(p):
            return "M" + " L".join(f"{num(x + u * s)},{num(y + v * s)}" for u, v in p) + " Z"

        glass = emb = leads = ""
        for k, p in enumerate(cells):
            if len(p) < 3:
                continue
            h = _hash(seed, k, 3)
            glass += f'<path d="{poly_path(p)}" fill="{from_oklch(0.40 + 0.20 * h, max(0.06, C0 * 1.1), H0 + (_hash(seed, k, 4) - 0.5) * 34)}"/>'
            emb += f'<path d="{poly_path(p)}" fill="{from_oklch(0.86 + 0.09 * _hash(seed, k, 5), 0.05 + 0.05 * h, 80 + 20 * h)}"/>'
            leads += f'<path d="{poly_path(p)}"/>'
        dm, mid = mask_of(d, n, f"{i}v")
        dl, bl = paint_mono(d, n, f"{i}l", lead)
        fl, bl = filtered(f"avd{i}", bl, f'<feMorphology operator="dilate" radius="{num(w * 0.75)}"/>', "130%")
        defs = dm + dl + fl
        defs += radial(f"avg{i}", n / 2, n * 0.42, s * 0.72, ((0, "#FFFFFF", 0.30), (0.6, "#FFFFFF", 0.05), (1, "#000000", 0.25)))
        inner = glass
        inner += f'<g fill="none" stroke="{lead}" stroke-width="{num(w)}" stroke-linejoin="round">{leads}</g>'
        inner += bl + f'<g mask="url(#{mid})">{emb}</g>'
        if n >= 64:
            defs += (f'<filter id="avn{i}" x="0" y="0" width="100%" height="100%">'
                     f'<feTurbulence type="fractalNoise" baseFrequency="{num(0.05 * 256 / n)}" numOctaves="3" seed="{seed % 97}"/>'
                     f'<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0.5 0 0 0 -0.18"/></filter>')
            inner += f'<rect width="{n}" height="{n}" filter="url(#avn{i})"/>'
        inner += fill_rect(n, f"url(#avg{i})")
        inner += f'<path d="{rounded(x + w, y + w, s - 2 * w, s - 2 * w, r - w)}" fill="none" stroke="{lead}" stroke-width="{num(w * 2)}"/>'
        fd, fb = frame(n, i, shape, inner, from_oklch(0.80, 0.06, 85), amber, 0.40)
        return defs + fd, fb

    # ── dotmatrix ─────────────────────────────────────────────────────────

    def style_dotmatrix(n, c, d, i, shape="folder"):
        """An LED dot-matrix display: a black panel with a grid of unlit dots, the emblem lit
        dot by dot (every dot whose center falls in the emblem) in a bright tone of the color,
        with a glow. At 24 px and below each pixel is a dot: the emblem's own pixel pattern."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape, 0.60)
        lit = tone(c, L=0.78, chroma=1.6)
        panel = mix("#141416", tone(c, L=0.20), 0.25)
        if n <= 24:
            de, be = paint_mono(d, n, i, lit)
            fd, fb = frame(n, i, shape, fill_rect(n, panel) + be, tone(c, L=0.45, chroma=0.8), lit)
            return de + fd, fb
        p = DOT_PITCH.get(n, max(2, round(n / 25)))
        rad = p * (0.30 if p >= 3 else 0.42)
        off = (n % p) / 2 + (p / 2 if (n // p) % 2 else 0)
        q = 0.15
        defs = (f'<pattern id="avp{i}" patternUnits="userSpaceOnUse" x="{num(off)}" y="{num(off)}" width="{p}" height="{p}">'
                f'<rect x="{num(p / 2 - q)}" y="{num(p / 2 - q)}" width="{num(2 * q)}" height="{num(2 * q)}" fill="#FFFFFF"/></pattern>'
                f'<pattern id="avu{i}" patternUnits="userSpaceOnUse" x="{num(off)}" y="{num(off)}" width="{p}" height="{p}">'
                f'<circle cx="{num(p / 2)}" cy="{num(p / 2)}" r="{num(rad)}" fill="{lit}" fill-opacity="0.13"/></pattern>')
        dm, mid = mask_of(d, n, f"{i}d")
        defs += dm
        blur = max(0.3, rad * 0.35)
        # dots: the centers kept by the emblem's mask, grown to round dots, then colored and glowing
        defs += (f'<filter id="avf{i}" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">'
                 f'<feComponentTransfer in="SourceAlpha"><feFuncA type="linear" slope="40"/></feComponentTransfer>'
                 f'<feMorphology operator="dilate" radius="{num(rad)}"/>'
                 f'<feGaussianBlur stdDeviation="{num(blur)}"/>'
                 f'<feComponentTransfer result="dots"><feFuncA type="linear" slope="4" intercept="-1.4"/></feComponentTransfer>'
                 f'<feFlood flood-color="{lit}"/><feComposite in2="dots" operator="in" result="color"/>'
                 f'<feGaussianBlur in="color" stdDeviation="{num(p * 0.45)}"/>'
                 f'<feComponentTransfer result="glow"><feFuncA type="linear" slope="0.8"/></feComponentTransfer>'
                 f'<feMerge><feMergeNode in="glow"/><feMergeNode in="color"/></feMerge></filter>')
        inner = fill_rect(n, panel)
        defs += radial(f"avg{i}", n / 2, y + s * 0.2, s * 0.9, ((0, "#FFFFFF", 0.07), (1, "#FFFFFF", 0)))
        inner += fill_rect(n, f"url(#avu{i})")
        inner += (f'<g filter="url(#avf{i})"><g mask="url(#{mid})"><rect width="{n}" height="{n}" fill="url(#avp{i})"/></g></g>')
        inner += fill_rect(n, f"url(#avg{i})")
        e = max(1.0, n / 64)
        inner += f'<path d="{rounded(x + e / 2, y + e / 2, s - e, s - e, r - e / 2)}" fill="none" stroke="#3A3A40" stroke-width="{num(e)}"/>'
        fd, fb = frame(n, i, shape, inner, "#4A4A52", lit, 0.40)
        return defs + fd, fb

    # ── neumorph ──────────────────────────────────────────────────────────

    def neumorph(style):
        bg = NEUMORPH_BG[style]
        dark_bg = oklch(bg)[0] < 0.5

        def draw(n, c, d, i, shape="folder"):
            """Soft UI: the tile in the background's own color, raised by two soft shadows (light
            at the top left, dark at the bottom right), the emblem pressed into it in the color."""
            room = 0.11
            x, y, s, r = box(n, room if n >= 32 else 0.055)
            d = emblem(d, n, shape, 0.50, room if n >= 32 else 0.055)
            ink = tone(c, L=0.72 if dark_bg else 0.58, chroma=1.15)
            face_hi, face_lo = tone(bg, dL=0.025), tone(bg, dL=-0.02)
            if n <= 24:
                de, be = paint_mono(d, n, i, ink)
                inner = fill_rect(n, bg) + be
                inner += f'<path d="{rounded(x + 0.5, y + 0.5, s - 1, s - 1, r)}" fill="none" stroke="{tone(bg, dL=-0.16 if not dark_bg else 0.14)}" stroke-width="1"/>'
                fd, fb = frame(n, i, shape, inner, tone(bg, dL=0.06), ink, 0)
                return de + fd, fb
            defs = grad(f"avg{i}", x, y, x + s, y + s, ((0, face_hi, None), (1, face_lo, None)))
            inner = fill_rect(n, f"url(#avg{i})")
            de, be = paint_mono(d, n, i, ink)
            o, b = max(0.6, n * 0.012), max(0.6, n * 0.012)
            fe, be = filtered(f"ave{i}", be,
                              f'<feOffset in="SourceAlpha" dx="{num(o)}" dy="{num(o)}"/><feGaussianBlur stdDeviation="{num(b)}" result="sh"/>'
                              f'<feComposite in="SourceAlpha" in2="sh" operator="out" result="rim"/>'
                              f'<feFlood flood-color="#000000" flood-opacity="0.45"/><feComposite in2="rim" operator="in" result="dark"/>'
                              f'<feOffset in="SourceAlpha" dx="{num(-o)}" dy="{num(-o)}"/><feGaussianBlur stdDeviation="{num(b)}" result="sh2"/>'
                              f'<feComposite in="SourceAlpha" in2="sh2" operator="out" result="rim2"/>'
                              f'<feFlood flood-color="#FFFFFF" flood-opacity="{0.25 if dark_bg else 0.6}"/><feComposite in2="rim2" operator="in" result="light"/>'
                              f'<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dark"/><feMergeNode in="light"/></feMerge>'
                              f'<feComposite in2="SourceAlpha" operator="in"/>', "130%")
            inner += be
            dd = n * 0.035

            def outer(body):
                hi = "#FFFFFF" if not dark_bg else tone(bg, dL=0.10)
                return filtered(f"avo{i}", body,
                                f'<feGaussianBlur in="SourceAlpha" stdDeviation="{num(dd)}" result="b"/>'
                                f'<feOffset in="b" dx="{num(dd)}" dy="{num(dd)}" result="o1"/>'
                                f'<feFlood flood-color="#000000" flood-opacity="{0.55 if dark_bg else 0.22}"/><feComposite in2="o1" operator="in" result="s1"/>'
                                f'<feOffset in="b" dx="{num(-dd)}" dy="{num(-dd)}" result="o2"/>'
                                f'<feFlood flood-color="{hi}" flood-opacity="{0.45 if dark_bg else 0.9}"/><feComposite in2="o2" operator="in" result="s2"/>'
                                f'<feMerge><feMergeNode in="s1"/><feMergeNode in="s2"/><feMergeNode in="SourceGraphic"/></feMerge>', "130%")
            fd, fb = frame(n, i, shape, inner, tone(bg, dL=0.05), ink, room=room, outer=outer)
            # the filter region of the double shadow must reach the margins on both sides
            fd = fd.replace(f'<filter id="avo{i}" x="-10%" y="-10%" width="120%" height="130%"',
                            f'<filter id="avo{i}" x="-25%" y="-25%" width="150%" height="150%"')
            return defs + de + fe + fd, fb
        return draw

    # ── origami ───────────────────────────────────────────────────────────

    def style_origami(n, c, d, i, shape="folder"):
        """Folded paper: a sheet folded once along its diagonal (two faces, a crease), the emblem
        folded in the color in four facets meeting at its center, each lit differently (light from
        the top left), lifted off the sheet by a soft shadow."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        paper_hi, paper_lo = "#F7F4EE", "#E6DFD2"
        x0, y0, x1, y1 = pixel_box(d)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        dm, mid = mask_of(d, n, f"{i}o")
        if n <= 24:
            inner = fill_rect(n, paper_hi)
            inner += (f'<g mask="url(#{mid})"><rect width="{n}" height="{n}" fill="{tone(c, L=0.62, chroma=1.1)}"/>'
                      f'<rect x="{num(round(cx))}" y="0" width="{n}" height="{n}" fill="{tone(c, L=0.48, chroma=1.1)}"/></g>')
            inner += f'<path d="{rounded(x + 0.5, y + 0.5, s - 1, s - 1, r)}" fill="none" stroke="#CFC6B6" stroke-width="1"/>'
            fd, fb = frame(n, i, shape, inner, "#FFFFFF", tone(c, L=0.60, chroma=1.2))
            return dm + fd, fb
        inner = fill_rect(n, paper_hi)
        inner += f'<path d="M{num(x + s)},{num(y)} L{num(x)},{num(y + s)} L{num(x + s + 1)},{num(y + s + 1)} Z" fill="{paper_lo}"/>'
        inner += f'<path d="M{num(x + s)},{num(y)} L{num(x)},{num(y + s)}" stroke="#FFFFFF" stroke-opacity="0.8" stroke-width="{num(max(0.6, n / 160))}"/>'
        X0, Y0, X1, Y1 = x0 - n, y0 - n, x1 + n, y1 + n
        facets = ((f"M{num(cx)},{num(cy)} L{num(X0)},{num(Y0)} L{num(X1)},{num(Y0)} Z", 0.74),
                  (f"M{num(cx)},{num(cy)} L{num(X0)},{num(Y0)} L{num(X0)},{num(Y1)} Z", 0.64),
                  (f"M{num(cx)},{num(cy)} L{num(X1)},{num(Y0)} L{num(X1)},{num(Y1)} Z", 0.52),
                  (f"M{num(cx)},{num(cy)} L{num(X0)},{num(Y1)} L{num(X1)},{num(Y1)} Z", 0.44))
        folded = "".join(f'<path d="{p}" fill="{tone(c, L=L, chroma=1.1)}"/>' for p, L in facets)
        folded += (f'<path d="M{num(X0)},{num(Y0)} L{num(X1)},{num(Y1)} M{num(X1)},{num(Y0)} L{num(X0)},{num(Y1)}" '
                   f'stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="{num(max(0.6, n / 128))}"/>')
        fe, emb = drop(f"ave{i}", f'<g mask="url(#{mid})">{folded}</g>', n, n * 0.02, n * 0.018, 0.30, dx=n * 0.008)
        inner += emb
        fd, fb = frame(n, i, shape, inner, "#FFFFFF", tone(c, L=0.62, chroma=1.2), 0.30)
        return dm + fe + fd, fb

    # ── helpers of the art styles ─────────────────────────────────────────

    def ring(d, n, key, color, w):
        """A line of width w around the emblem's outside (and its holes)."""
        de, be = paint_mono(d, n, key, color)
        fd, be = filtered(f"avq{key}", be, f'<feMorphology in="SourceGraphic" operator="dilate" radius="{num(w)}" result="g"/>'
                                           f'<feComposite in="g" in2="SourceGraphic" operator="out"/>', "130%")
        return de + fd, be

    def grown(d, n, key, color, w):
        """The emblem in a color, grown by w all around (an outline drawn under it)."""
        de, be = paint_mono(d, n, key, color)
        fd, be = filtered(f"avw{key}", be, f'<feMorphology in="SourceGraphic" operator="dilate" radius="{num(w)}"/>', "130%")
        return de + fd, be

    def inset(fid, body, o, b, dark, light):
        """Pressed in: a dark rim at the top left inside the shape, a light one at the bottom right."""
        return filtered(fid, body,
                        f'<feOffset in="SourceAlpha" dx="{num(o)}" dy="{num(o)}"/><feGaussianBlur stdDeviation="{num(b)}" result="sh"/>'
                        f'<feComposite in="SourceAlpha" in2="sh" operator="out" result="rim"/>'
                        f'<feFlood flood-color="#000000" flood-opacity="{num(dark)}"/><feComposite in2="rim" operator="in" result="dk"/>'
                        f'<feOffset in="SourceAlpha" dx="{num(-o)}" dy="{num(-o)}"/><feGaussianBlur stdDeviation="{num(b)}" result="sh2"/>'
                        f'<feComposite in="SourceAlpha" in2="sh2" operator="out" result="rim2"/>'
                        f'<feFlood flood-color="#FFFFFF" flood-opacity="{num(light)}"/><feComposite in2="rim2" operator="in" result="lt"/>'
                        f'<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dk"/><feMergeNode in="lt"/></feMerge>'
                        f'<feComposite in2="SourceAlpha" operator="in"/>', "130%")

    def noise(fid, n, freq, octaves, seed, alpha_row, kind="fractalNoise"):
        """A filter painting generated noise over its region: alpha_row maps the noise to opacity."""
        return (f'<filter id="{fid}" x="0" y="0" width="100%" height="100%">'
                f'<feTurbulence type="{kind}" baseFrequency="{freq}" numOctaves="{octaves}" seed="{seed}"/>'
                f'<feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  {alpha_row}"/></filter>')

    def seed_of(d):
        return sum(ord(ch) * (k + 1) for k, ch in enumerate(d.get("icon", "x")))

    def hue_of(c):
        return oklch(c)[2]

    def border(n, color, w, room=None):
        x, y, s, r = box(n, room)
        return f'<path d="{rounded(x + w / 2, y + w / 2, s - w, s - w, max(0.5, r - w / 2))}" fill="none" stroke="{color}" stroke-width="{num(w)}"/>'

    # ── aurora ────────────────────────────────────────────────────────────

    def style_aurora(n, c, d, i, shape="folder"):
        """Northern lights: a night tile crossed by soft veils of the color and two neighboring
        hues, a few stars, the emblem in glowing white."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        H = hue_of(c)
        top, bottom = from_oklch(0.17, 0.04, H + 40), from_oklch(0.26, 0.06, H)
        defs = grad(f"avg{i}", 0, y, 0, y + s, ((0, top, None), (1, bottom, None)))
        inner = fill_rect(n, f"url(#avg{i})")
        if n <= 24:
            inner += f'<rect x="0" y="{num(y + s * 0.55)}" width="{n}" height="{n}" fill="{from_oklch(0.55, 0.14, H)}" opacity="0.7"/>'
            de, be = paint_mono(d, n, i, "#FFFFFF")
            fd, fb = frame(n, i, shape, inner + be, from_oklch(0.80, 0.08, H), "#FFFFFF")
            return defs + de + fd, fb
        veils = ""
        for k, dh in enumerate((-55, 0, 50)):
            cx, cy = x + s * (0.22 + 0.28 * k), y + s * (0.30 + 0.17 * k)
            veils += (f'<ellipse cx="{num(cx)}" cy="{num(cy)}" rx="{num(s * 0.62)}" ry="{num(s * 0.10)}" '
                      f'transform="rotate({-28 + 12 * k} {num(cx)} {num(cy)})" fill="{from_oklch(0.74, 0.17, H + dh)}" opacity="0.75"/>')
        fv, veils = filtered(f"avv{i}", veils, f'<feGaussianBlur stdDeviation="{num(s * 0.07)}"/>', "120%")
        defs += fv.replace('x="-10%" y="-10%" width="120%"', 'x="-40%" y="-40%" width="180%"').replace('height="120%"', 'height="180%"')
        inner += veils
        if n >= 64:
            sd = seed_of(d)
            for k in range(9):
                inner += (f'<circle cx="{num(x + s * (0.08 + 0.84 * _hash(sd, k, 7)))}" cy="{num(y + s * (0.06 + 0.40 * _hash(sd, k, 8)))}" '
                          f'r="{num(n * (0.004 + 0.004 * _hash(sd, k, 9)))}" fill="#FFFFFF" opacity="0.8"/>')
        de, be = paint_mono(d, n, i, "#FFFFFF", glow=(from_oklch(0.85, 0.12, H), 0.6))
        fe, be = drop(f"ave{i}", be, n, n * 0.012, n * 0.02, 0.45)
        inner += be
        fd, fb = frame(n, i, shape, inner, from_oklch(0.80, 0.08, H), "#FFFFFF", 0.40)
        return defs + de + fe + fd, fb

    # ── comic ─────────────────────────────────────────────────────────────

    def style_comic(n, c, d, i, shape="folder"):
        """A comic-book panel: a thick black outline, a flat color, a shadow in a dot screen at
        the bottom right, a pale yellow burst behind the emblem, the emblem in the color outlined
        in black."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape, 0.50)
        ink = "#111111"
        flat = tone(c, L=0.66, chroma=1.25)
        if n <= 24:
            de, be = paint_mono(d, n, i, "#FFFFFF")
            inner = fill_rect(n, flat) + be + border(n, ink, 1)
            fd, fb = frame(n, i, shape, inner, "#FFF4B0", "#FFF4B0", 0)
            return de + fd, fb
        w = max(1.0, n * 0.035)
        p = max(2.0, n / 22)
        defs = (f'<pattern id="avp{i}" patternUnits="userSpaceOnUse" width="{num(p)}" height="{num(p)}" patternTransform="rotate(45)">'
                f'<circle cx="{num(p / 2)}" cy="{num(p / 2)}" r="{num(p * 0.28)}" fill="{tone(c, L=0.42, chroma=1.2)}"/></pattern>')
        inner = fill_rect(n, flat)
        inner += f'<path d="M{num(x + s)},{num(y + s * 0.25)} L{num(x + s)},{num(y + s + 1)} L{num(x + s * 0.25)},{num(y + s + 1)} Z" fill="url(#avp{i})"/>'
        cx, cy, k = n / 2, n / 2, 16
        R1, R2 = s * 0.43, s * 0.33
        pts = " ".join(f"{num(cx + (R1 if j % 2 == 0 else R2) * math.cos(math.pi * j / k - math.pi / 2))},"
                       f"{num(cy + (R1 if j % 2 == 0 else R2) * math.sin(math.pi * j / k - math.pi / 2))}" for j in range(2 * k))
        inner += f'<polygon points="{pts}" fill="#FFF4B0" stroke="{ink}" stroke-width="{num(w * 0.6)}" stroke-linejoin="round"/>'
        dg, bg = grown(d, n, f"{i}g", ink, w * 0.55)
        de, be = paint_mono(d, n, i, tone(c, L=0.55, chroma=1.25))
        inner += bg + be + border(n, ink, w)
        fd, fb = frame(n, i, shape, inner, "#FFF4B0", "#FFF4B0", 0.30)
        return defs + dg + de + fd, fb

    # ── marble ────────────────────────────────────────────────────────────

    def style_marble(n, c, d, i, shape="folder"):
        """Veined marble tinted with the color, the emblem engraved into it and filled with gold."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        base = mix("#F2EFEA", tone(c, L=0.86, chroma=0.6), 0.30)
        gold = ("#FCEBA0", "#D9AE48", "#8F6A1C")
        defs = grad(f"avo{i}", 0, 0, 0, n, ((0, gold[0], None), (0.5, gold[1], None), (1, gold[2], None)))
        if n <= 24:
            de, be = paint_mono(d, n, i, gold[2])
            inner = fill_rect(n, base) + be + border(n, tone(c, L=0.70, chroma=0.4), 1)
            fd, fb = frame(n, i, shape, inner, "#FFFFFF", gold[1], 0)
            return defs + de + fd, fb
        sd = seed_of(d) % 97
        k = 256 / n
        vein = tone(c, L=0.45, chroma=0.5)
        defs += grad(f"avg{i}", x, y, x + s, y + s, ((0, "#FFFFFF", None), (1, base, None)))
        # veins: thin bands of turbulence near one value, colored, softened
        defs += (f'<filter id="avm{i}" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">'
                 f'<feTurbulence type="turbulence" baseFrequency="{num(0.010 * k)} {num(0.022 * k)}" numOctaves="4" seed="{sd}"/>'
                 f'<feColorMatrix type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1 0 0 0 0"/>'
                 f'<feComponentTransfer><feFuncA type="table" tableValues="0 0.9 0.15 0 0 0 0 0 0 0"/>'
                 f'<feFuncR type="linear" slope="0" intercept="{num(int(vein[1:3], 16) / 255)}"/>'
                 f'<feFuncG type="linear" slope="0" intercept="{num(int(vein[3:5], 16) / 255)}"/>'
                 f'<feFuncB type="linear" slope="0" intercept="{num(int(vein[5:7], 16) / 255)}"/></feComponentTransfer>'
                 f'<feGaussianBlur stdDeviation="{num(max(0.3, n / 300))}"/>'
                 f'</filter>')
        inner = fill_rect(n, f"url(#avg{i})") + f'<rect width="{n}" height="{n}" filter="url(#avm{i})" opacity="0.55"/>'
        inner += f'<rect width="{n}" height="{n}" filter="url(#avn{i})"/>'
        defs += noise(f"avn{i}", n, num(0.6 * min(1.0, k / 2)), 2, sd + 3, "0 0 0 0.10 -0.03")
        de, be = paint_mono(d, n, i, f"url(#avo{i})")
        fe, be = inset(f"ave{i}", be, max(0.6, n * 0.010), max(0.5, n * 0.008), 0.55, 0.5)
        inner += be + border(n, rgba("#FFFFFF", 0.6), max(1.0, n / 96))
        fd, fb = frame(n, i, shape, inner, "#FFFFFF", gold[1], 0.30)
        return defs + de + fe + fd, fb

    # ── watercolor ────────────────────────────────────────────────────────

    def style_watercolor(n, c, d, i, shape="folder"):
        """A watercolor wash on grained paper: a pool of the color with wandering edges, pigment
        gathered along them, the emblem left as white paper."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape, 0.52)
        paper = "#F7F2E8"
        wash = tone(c, L=0.62, chroma=1.1)
        if n <= 24:
            de, be = paint_mono(d, n, i, paper)
            m = 2 if n <= 16 else 3
            inner = fill_rect(n, paper) + f'<rect x="{num(x + m - 1)}" y="{num(y + m - 1)}" width="{num(s - 2 * m + 2)}" height="{num(s - 2 * m + 2)}" rx="2" fill="{wash}"/>' + be
            fd, fb = frame(n, i, shape, inner, "#FFFFFF", wash, 0)
            return de + fd, fb
        sd = seed_of(d) % 97
        k = 256 / n
        inset_ = s * 0.08
        blob = f'<path d="{rounded(x + inset_, y + inset_, s - 2 * inset_, s - 2 * inset_, s * 0.20)}" fill="{wash}"/>'
        scale = n * 0.06
        fw = (f'<filter id="avb{i}" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">'
              f'<feTurbulence type="fractalNoise" baseFrequency="{num(0.012 * k)}" numOctaves="3" seed="{sd}" result="t"/>'
              f'<feDisplacementMap in="SourceGraphic" in2="t" scale="{num(scale)}" xChannelSelector="R" yChannelSelector="G" result="w"/>'
              f'<feMorphology in="w" operator="erode" radius="{num(n * 0.02)}" result="core"/>'
              f'<feComposite in="w" in2="core" operator="out" result="edge"/>'
              f'<feFlood flood-color="{tone(c, L=0.45, chroma=1.2)}" flood-opacity="0.55"/><feComposite in2="edge" operator="in" result="rim"/>'
              f'<feGaussianBlur in="rim" stdDeviation="{num(n * 0.006)}" result="rimb"/>'
              f'<feComponentTransfer in="w" result="body"><feFuncA type="linear" slope="0.82"/></feComponentTransfer>'
              f'<feMerge><feMergeNode in="body"/><feMergeNode in="rimb"/></feMerge></filter>')
        defs = fw + noise(f"avn{i}", n, num(0.5 * min(1.0, k / 2)), 3, sd + 5, "0 0 0 0.22 -0.08")
        de, be = paint_mono(d, n, i, paper)
        fe, be = filtered(f"ave{i}", be, f'<feTurbulence type="fractalNoise" baseFrequency="{num(0.05 * k)}" numOctaves="2" seed="{sd + 1}" result="t"/>'
                                         f'<feDisplacementMap in="SourceGraphic" in2="t" scale="{num(n * 0.012)}" xChannelSelector="R" yChannelSelector="G"/>', "120%")
        inner = fill_rect(n, paper) + f'<g filter="url(#avb{i})">{blob}</g>' + be
        inner += f'<rect width="{n}" height="{n}" filter="url(#avn{i})"/>'
        fd, fb = frame(n, i, shape, inner, "#FFFFFF", wash, 0.25)
        return defs + de + fe + fd, fb

    # ── carbon ────────────────────────────────────────────────────────────

    def style_carbon(n, c, d, i, shape="folder"):
        """Woven carbon fiber, a rim of the color, the emblem in brushed aluminium."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        rim = tone(c, L=0.62, chroma=1.3)
        metal = grad(f"avo{i}", 0, 0, 0, n, ((0, "#F4F5F7", None), (0.48, "#B9BEC6", None), (0.52, "#A3A9B2", None), (1, "#E2E5EA", None)))
        if n <= 24:
            de, be = paint_mono(d, n, i, "#D9DCE1")
            inner = fill_rect(n, "#1E1F23") + be + border(n, rim, 1)
            fd, fb = frame(n, i, shape, inner, "#5A5D64", rim, 0)
            return de + fd, fb
        defs = metal
        inner = fill_rect(n, "#18191C")
        if n >= 48:
            w = n / 16 if n >= 96 else n / 12
            h = w / 2
            defs += (grad(f"avh{i}", 0, 0, 0, h, ((0, "#34363C", None), (1, "#121316", None)))
                     + grad(f"avv{i}", 0, 0, h, 0, ((0, "#2C2E33", None), (1, "#0F1012", None))))
            defs = defs.replace(f'id="avh{i}" x1="0" y1="0" x2="0" y2="{num(h)}" gradientUnits="userSpaceOnUse"',
                                f'id="avh{i}" x1="0" y1="0" x2="0" y2="1"')
            defs = defs.replace(f'id="avv{i}" x1="0" y1="0" x2="{num(h)}" y2="0" gradientUnits="userSpaceOnUse"',
                                f'id="avv{i}" x1="0" y1="0" x2="1" y2="0"')
            defs += (f'<pattern id="avp{i}" patternUnits="userSpaceOnUse" width="{num(w)}" height="{num(w)}" patternTransform="rotate(45)">'
                     f'<rect width="{num(h)}" height="{num(h)}" fill="url(#avh{i})"/><rect x="{num(h)}" width="{num(h)}" height="{num(h)}" fill="url(#avv{i})"/>'
                     f'<rect y="{num(h)}" width="{num(h)}" height="{num(h)}" fill="url(#avv{i})"/><rect x="{num(h)}" y="{num(h)}" width="{num(h)}" height="{num(h)}" fill="url(#avh{i})"/>'
                     f'</pattern>')
            inner += fill_rect(n, f"url(#avp{i})")
        defs += grad(f"avs{i}", x, y, x + s, y + s, ((0, "#FFFFFF", 0.16), (0.45, "#FFFFFF", 0.02), (0.55, "#FFFFFF", 0.0), (1, "#FFFFFF", 0.08)))
        inner += fill_rect(n, f"url(#avs{i})")
        de, be = paint_mono(d, n, i, f"url(#avo{i})")
        if n >= 64:
            defs += (f'<pattern id="avl{i}" patternUnits="userSpaceOnUse" width="{n}" height="{num(max(1.5, n / 85))}">'
                     f'<rect width="{n}" height="{num(max(0.5, n / 300))}" fill="#000000" opacity="0.10"/></pattern>')
            dm, mid = mask_of(d, n, f"{i}b")
            defs += dm
            be += f'<g mask="url(#{mid})"><rect width="{n}" height="{n}" fill="url(#avl{i})"/></g>'
        fe, be = drop(f"ave{i}", be, n, n * 0.015, n * 0.015, 0.6)
        inner += be + border(n, rim, max(1.0, n * 0.022))
        fd, fb = frame(n, i, shape, inner, "#6A6D75", rim, 0.40)
        return defs + de + fe + fd, fb

    # ── glitch ────────────────────────────────────────────────────────────

    def style_glitch(n, c, d, i, shape="folder"):
        """Cyberpunk glitch: a near-black tile with scanlines, the emblem in a neon tone of the
        color split into cyan and magenta channels, a few horizontal slices shifted aside."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        H = hue_of(c)
        base = from_oklch(0.15, 0.03, H)
        neon = tone(c, L=0.80, chroma=1.5)
        if n <= 24:
            de, be = paint_mono(d, n, i, neon)
            fd, fb = frame(n, i, shape, fill_rect(n, base) + be + border(n, from_oklch(0.35, 0.10, H), 1), "#FF2BD6", "#00F0FF", 0)
            return de + fd, fb
        sd = seed_of(d)
        o = max(0.8, n * 0.018)
        dc, bc = paint_mono(d, n, f"{i}c", "#00E5FF")
        dm, bm = paint_mono(d, n, f"{i}m", "#FF2BD6")
        de, be = paint_mono(d, n, i, neon, glow=(neon, 0.5))
        defs = dc + dm + de
        x0, y0, x1, y1 = pixel_box(d)
        bands, k = "", 6
        main = ""
        for j in range(k):
            by0, by1 = y0 + (y1 - y0) * j / k, y0 + (y1 - y0) * (j + 1) / k
            shift = (_hash(sd, j, 11) - 0.5) * n * 0.08 if _hash(sd, j, 12) > 0.6 else 0
            defs += f'<clipPath id="avc{i}_{j}"><rect x="0" y="{num(by0 - (0.5 if j == 0 else 0))}" width="{n}" height="{num(by1 - by0 + (1 if j in (0, k - 1) else 0))}"/></clipPath>'
            main += f'<g clip-path="url(#avc{i}_{j})"><g transform="translate({num(shift)} 0)">{be}</g></g>'
        inner = fill_rect(n, base)
        defs += radial(f"avg{i}", n / 2, n / 2, s * 0.7, ((0, neon, 0.18), (1, neon, 0)))
        inner += fill_rect(n, f"url(#avg{i})")
        inner += (f'<g style="mix-blend-mode:screen"><g transform="translate({num(-o)} 0)" opacity="0.85">{bc}</g>'
                  f'<g transform="translate({num(o)} {num(o * 0.3)})" opacity="0.85">{bm}</g></g>' + main)
        if n >= 48:
            p = max(2.0, n / 64)
            defs += (f'<pattern id="avs{i}" patternUnits="userSpaceOnUse" width="{n}" height="{num(p * 1.5)}">'
                     f'<rect width="{n}" height="{num(p * 0.5)}" fill="#000000" opacity="0.30"/></pattern>')
            inner += fill_rect(n, f"url(#avs{i})")
        inner += border(n, from_oklch(0.40, 0.12, H), max(1.0, n / 96))
        fd, fb = frame(n, i, shape, inner, "#FF2BD6", "#00F0FF", 0.40)
        return defs + fd, fb

    # ── synthwave ─────────────────────────────────────────────────────────

    def style_synthwave(n, c, d, i, shape="folder"):
        """1980s synthwave: a night sky over a perspective grid in the color, a striped setting sun
        behind the emblem, the emblem in chrome (sky above its middle, ground below)."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape, 0.50)
        H = hue_of(c)
        line = tone(c, L=0.72, chroma=1.5)
        sky = grad(f"avk{i}", 0, y, 0, y + s, ((0, "#140A33", None), (0.62, "#4A1663", None), (0.62, "#12082A", None), (1, "#1E0B3E", None)))
        x0, y0, x1, y1 = pixel_box(d)
        chrome = grad(f"avo{i}", 0, y0, 0, y1, ((0, "#FFFFFF", None), (0.48, "#8FD4FF", None), (0.50, "#3A1E5C", None), (0.75, "#C86BD8", None), (1, "#FFD6F5", None)))
        if n <= 24:
            de, be = paint_mono(d, n, i, "#FFFFFF")
            inner = fill_rect(n, "url(#avk%s)" % i) + be
            fd, fb = frame(n, i, shape, inner, line, line, 0)
            return sky + de + fd, fb
        hz = y + s * 0.62
        defs = sky + chrome + grad(f"avu{i}", 0, y + s * 0.12, 0, hz, ((0, "#FFE27A", None), (1, "#FF3D9A", None)))
        inner = fill_rect(n, f"url(#avk{i})")
        R = s * 0.30
        stripes = "".join(f'<rect x="0" y="{num(hz - R * (0.62 - 0.17 * k))}" width="{n}" height="{num(R * (0.04 + 0.025 * k))}" fill="#000000"/>'
                          for k in range(4))
        defs += (f'<mask id="avm{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{n}" height="{n}">'
                 f'<rect width="{n}" height="{n}" fill="#FFFFFF"/>{stripes}<rect x="0" y="{num(hz)}" width="{n}" height="{n}" fill="#000000"/></mask>')
        inner += f'<circle cx="{num(n / 2)}" cy="{num(hz - R * 0.25)}" r="{num(R)}" fill="url(#avu{i})" mask="url(#avm{i})"/>'
        lw = max(0.6, n / 170)
        grid = ""
        for k in range(1, 7):
            t = (k / 6) ** 1.8
            grid += f'<line x1="0" y1="{num(hz + (y + s - hz) * t)}" x2="{n}" y2="{num(hz + (y + s - hz) * t)}"/>'
        for k in range(-6, 7):
            grid += f'<line x1="{num(n / 2 + k * s * 0.03)}" y1="{num(hz)}" x2="{num(n / 2 + k * s * 0.32)}" y2="{num(y + s)}"/>'
        fg, grid = filtered(f"avl{i}", f'<g stroke="{line}" stroke-width="{num(lw)}">{grid}</g>',
                            f'<feGaussianBlur stdDeviation="{num(lw * 1.5)}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>')
        defs += fg
        inner += f'<line x1="0" y1="{num(hz)}" x2="{n}" y2="{num(hz)}" stroke="{line}" stroke-width="{num(lw * 1.5)}"/>' + grid
        dg, bg = grown(d, n, f"{i}g", "#1A0830", max(0.6, n * 0.012))
        de, be = paint_mono(d, n, i, f"url(#avo{i})")
        fe, be = drop(f"ave{i}", bg + be, n, n * 0.012, n * 0.02, 0.5, "#FF3D9A")
        inner += be
        fd, fb = frame(n, i, shape, inner, line, line, 0.40)
        return defs + dg + de + fe + fd, fb

    # ── sketch ────────────────────────────────────────────────────────────

    def style_sketch(n, c, d, i, shape="folder"):
        """A pencil sketch on paper: the emblem's outline drawn twice with a slightly trembling
        line, hatched in pencil over a light wash of the color laid a little off."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape)
        paper, lead = "#FAF8F2", "#33343A"
        if n <= 24:
            de, be = paint_mono(d, n, i, tone(c, L=0.45, chroma=1.0))
            fd, fb = frame(n, i, shape, fill_rect(n, paper) + be + border(n, "#8C8A84", 1), "#FFFFFF", tone(c, L=0.55), 0)
            return de + fd, fb
        sd = seed_of(d) % 97
        k = 256 / n
        w = max(0.6, n * 0.008)
        wob = (f'<feTurbulence type="fractalNoise" baseFrequency="{num(0.04 * k)}" numOctaves="2" seed="{sd}" result="t"/>'
               f'<feDisplacementMap in="SourceGraphic" in2="t" scale="{num(n * 0.014)}" xChannelSelector="R" yChannelSelector="G"/>')
        dw, bw = paint_mono(d, n, f"{i}w", tone(c, L=0.78, chroma=0.9))
        fw, bw = filtered(f"avw{i}", f'<g transform="translate({num(n * 0.02)} {num(n * 0.015)})">{bw}</g>', wob, "120%")
        p = max(2.0, n / 40)
        defs = dw + fw + (f'<pattern id="avh{i}" patternUnits="userSpaceOnUse" width="{num(p)}" height="{num(p)}" patternTransform="rotate(-40)">'
                          f'<rect width="{num(p)}" height="{num(w * 0.7)}" fill="{lead}" opacity="0.55"/></pattern>')
        dm, mid = mask_of(d, n, f"{i}h")
        defs += dm
        hatch = f'<g mask="url(#{mid})"><rect width="{n}" height="{n}" fill="url(#avh{i})"/></g>'
        d1, r1 = ring(d, n, f"{i}a", lead, w)
        d2, r2 = ring(d, n, f"{i}b", lead, w * 0.6)
        f1, r1 = filtered(f"avx{i}", r1, wob, "120%")
        f2, r2 = filtered(f"avy{i}", f'<g transform="translate({num(n * 0.006)} {num(-n * 0.005)})" opacity="0.7">{r2}</g>',
                          wob.replace(f'seed="{sd}"', f'seed="{sd + 9}"'), "120%")
        defs += d1 + d2 + f1 + f2 + noise(f"avn{i}", n, num(0.6 * min(1.0, k / 2)), 2, sd + 4, "0 0 0 0.10 -0.03")
        inner = fill_rect(n, paper) + f'<rect width="{n}" height="{n}" filter="url(#avn{i})"/>' + bw + hatch + r1 + r2
        fb_, bb = filtered(f"avz{i}", border(n, "#7E7C76", max(0.8, n * 0.007)), wob.replace(f'seed="{sd}"', f'seed="{sd + 2}"'), "120%")
        defs += fb_
        inner += bb
        fd, fb = frame(n, i, shape, inner, "#FFFFFF", tone(c, L=0.55, chroma=1.2), 0.25)
        return defs + fd, fb

    # ── guilloche ─────────────────────────────────────────────────────────

    def rosette(cx, cy, R, rr, dd, steps=900, turns=None):
        """A hypotrochoid of the unit circle (R = 1) scaled to radius R: the guilloche curve."""
        frac = rr
        turns = turns or 1
        pts = []
        q = (1 - frac) / frac
        for k in range(steps + 1):
            t = 2 * math.pi * turns * k / steps
            u = (1 - frac) * math.cos(t) + dd * math.cos(q * t)
            v = (1 - frac) * math.sin(t) - dd * math.sin(q * t)
            pts.append((cx + u * R / (1 - frac + dd), cy + v * R / (1 - frac + dd)))
        return "M" + " L".join(f"{num(a)},{num(b)}" for a, b in pts)

    def style_guilloche(n, c, d, i, shape="folder"):
        """A banknote: tinted security paper with guilloche rosettes in the color, a double frame,
        the emblem engraved in line hatching inside a solid outline."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape, 0.50)
        paper = mix("#F3EEDC", tone(c, L=0.90, chroma=0.6), 0.35)
        ink = tone(c, L=0.32, chroma=0.9)
        if n <= 24:
            de, be = paint_mono(d, n, i, ink)
            fd, fb = frame(n, i, shape, fill_rect(n, paper) + be + border(n, ink, 1), "#FFFFFF", ink, 0)
            return de + fd, fb
        line = tone(c, L=0.60, chroma=0.9)
        lw = max(0.35, n / 400)
        inner = fill_rect(n, paper)
        if n >= 64:
            g = (rosette(n / 2, n / 2, s * 0.47, 3 / 11, 0.42, 1400, 3)
                 + rosette(n / 2, n / 2, s * 0.40, 2 / 9, 0.30, 1200, 2))
            inner += f'<path d="{g}" fill="none" stroke="{line}" stroke-width="{num(lw)}" opacity="0.75"/>'
        e = max(1.0, n / 90)
        inner += border(n, ink, e) + f'<path d="{rounded(x + e * 3, y + e * 3, s - e * 6, s - e * 6, max(0.5, r - e * 3))}" fill="none" stroke="{ink}" stroke-width="{num(e * 0.5)}"/>'
        dp = max(1.4, n / 70)
        defs = (f'<pattern id="avh{i}" patternUnits="userSpaceOnUse" width="{n}" height="{num(dp)}">'
                f'<rect width="{n}" height="{num(dp * 0.5)}" fill="{ink}"/></pattern>')
        dm, mid = mask_of(d, n, f"{i}h")
        dr, br = ring(d, n, f"{i}r", ink, 0)
        do_, bo = paint_mono(d, n, f"{i}o", paper)
        fo, bo = filtered(f"avk{i}", bo, f'<feMorphology in="SourceGraphic" operator="dilate" radius="{num(n * 0.022)}"/>', "130%")
        de2, be2 = paint_mono(d, n, f"{i}e", ink)
        fe2, be2 = filtered(f"avj{i}", be2, f'<feMorphology in="SourceGraphic" operator="erode" radius="{num(max(0.5, n / 160))}" result="in"/>'
                                            f'<feComposite in="SourceGraphic" in2="in" operator="out"/>', "130%")
        defs += dm + do_ + fo + de2 + fe2
        inner += bo + f'<g mask="url(#{mid})"><rect width="{n}" height="{n}" fill="url(#avh{i})"/></g>' + be2
        fd, fb = frame(n, i, shape, inner, "#FFFFFF", ink, 0.25)
        return defs + fd, fb

    # ── pcb ───────────────────────────────────────────────────────────────

    def style_pcb(n, c, d, i, shape="folder"):
        """A printed circuit board: solder mask in a deep tone of the color, a few traces ending in
        pads and vias, the emblem as a gold (ENIG) copper pour framed by a white silkscreen line."""
        x, y, s, r = box(n)
        d = emblem(d, n, shape, 0.52)
        mask_c = tone(c, L=0.38, chroma=0.85)
        gold = ("#F2D27A", "#C9963A")
        defs = grad(f"avo{i}", 0, 0, n, n, ((0, gold[0], None), (1, gold[1], None)))
        if n <= 24:
            de, be = paint_mono(d, n, i, gold[0])
            fd, fb = frame(n, i, shape, fill_rect(n, mask_c) + be, tone(c, L=0.55, chroma=0.8), "#7CFF6B", 0)
            return defs + de + fd, fb
        sd = seed_of(d)
        trace = tone(c, L=0.46, chroma=0.9)
        tw = max(1.0, n * 0.024)
        inner = fill_rect(n, mask_c)
        traces, pads = "", ""
        for k in range(7):
            side = k % 4
            t = 0.15 + 0.7 * _hash(sd, k, 21)
            L1 = s * (0.12 + 0.14 * _hash(sd, k, 22))
            L2 = s * (0.10 + 0.12 * _hash(sd, k, 23))
            if side == 0:
                p0, dx, dy = (x + s * t, y), (0, 1), (1 if _hash(sd, k, 24) > 0.5 else -1)
            elif side == 1:
                p0, dx, dy = (x + s, y + s * t), (-1, 0), (1 if _hash(sd, k, 24) > 0.5 else -1)
            elif side == 2:
                p0, dx, dy = (x + s * t, y + s), (0, -1), (1 if _hash(sd, k, 24) > 0.5 else -1)
            else:
                p0, dx, dy = (x, y + s * t), (1, 0), (1 if _hash(sd, k, 24) > 0.5 else -1)
            p1 = (p0[0] + dx[0] * L1, p0[1] + dx[1] * L1)
            diag = (dx[0] - dx[1] * dy, dx[1] + dx[0] * dy)
            p2 = (p1[0] + diag[0] * L2 * 0.7, p1[1] + diag[1] * L2 * 0.7)
            traces += f'<path d="M{num(p0[0])},{num(p0[1])} L{num(p1[0])},{num(p1[1])} L{num(p2[0])},{num(p2[1])}"/>'
            pads += (f'<circle cx="{num(p2[0])}" cy="{num(p2[1])}" r="{num(tw * 1.3)}" fill="url(#avo{i})"/>'
                     f'<circle cx="{num(p2[0])}" cy="{num(p2[1])}" r="{num(tw * 0.5)}" fill="#151515"/>')
        inner += f'<g fill="none" stroke="{trace}" stroke-width="{num(tw)}" stroke-linecap="round" stroke-linejoin="round">{traces}</g>'
        if n >= 48:
            inner += pads
        dk, bk = grown(d, n, f"{i}k", mask_c, n * 0.045)
        de, be = paint_mono(d, n, i, f"url(#avo{i})")
        fe, be = inset(f"ave{i}", be, max(0.5, n * 0.006), max(0.4, n * 0.005), 0.35, 0.45)
        inner += bk
        # the silkscreen line sits off the pour, around the cleared ring
        dsil, bsil = paint_mono(d, n, f"{i}l", "#F4F4F0")
        fsil, bsil = filtered(f"avu{i}", bsil, f'<feMorphology in="SourceGraphic" operator="dilate" radius="{num(n * 0.03 + max(0.6, n * 0.008))}" result="o"/>'
                                               f'<feMorphology in="SourceGraphic" operator="dilate" radius="{num(n * 0.03)}" result="i"/>'
                                               f'<feComposite in="o" in2="i" operator="out"/>', "130%")
        inner += bsil + be
        if n >= 64:
            for k in range(3):
                inner += (f'<rect x="{num(x + s * (0.10 + 0.05 * k))}" y="{num(y + s * 0.88)}" width="{num(s * 0.03)}" height="{num(s * 0.045)}" '
                          f'fill="#F4F4F0" opacity="0.85"/>')
        fd, fb = frame(n, i, shape, inner, tone(c, L=0.55, chroma=0.8), "#7CFF6B", 0.35)
        return defs + dk + de + fe + dsil + fsil + fd, fb
    # ── onyx ──────────────────────────────────────────────────────────────

    ONYX = {"ratio": 0.27, "share": 0.65}

    def style_onyx(n, c, d, i, shape="folder"):
        """After the Factory application icon, measured on its 256 px picture: a near-black tile
        with large rounded corners, a plain vertical gradient (#212121 at the top to #0D0D0D at the
        bottom), from 64 px a faint hairline of light all around it, brighter along the top (none below, as in the
        reference's own small images), no shadow outside, the
        emblem in brushed silver (light at the top, greyer at the bottom) with a soft dark shadow.
        One look for the whole series: the icon's color is left out, as in the reference."""
        room, ratio = None, ONYX["ratio"]
        x, y, s, r = box(n, room, ratio)
        d = emblem(d, n, shape, ONYX["share"], room)
        if n <= 24:
            de, be = paint_mono(d, n, i, "#E4E4E4")
            fd, fb = frame(n, i, shape, fill_rect(n, "#181818") + be, "#6A6A6A", "#E4E4E4", 0, room=room, ratio=ratio)
            return de + fd, fb
        defs = grad(f"avg{i}", 0, y, 0, y + s, ((0, "#212121", None), (1, "#0D0D0D", None)))
        inner = fill_rect(n, f"url(#avg{i})")
        x0, y0, x1, y1 = pixel_box(d)
        defs += grad(f"avo{i}", 0, y0, 0, y1, ((0, "#F4F4F4", None), (0.55, "#D6D6D6", None), (1, "#B4B4B4", None)))
        de, be = paint_mono(d, n, i, f"url(#avo{i})")
        fe, be = drop(f"ave{i}", be, n, n * 0.012, n * 0.018, 0.55)
        inner += be
        if n >= 64:
            e = n / 128
            defs += grad(f"avr{i}", 0, y, 0, y + s, ((0, "#FFFFFF", 0.26), (0.05, "#FFFFFF", 0.07), (0.95, "#FFFFFF", 0.06),
                                                     (1, "#FFFFFF", 0.10)))
            inner += f'<path d="{rounded(x + e / 2, y + e / 2, s - e, s - e, r - e / 2)}" fill="none" stroke="url(#avr{i})" stroke-width="{num(e)}"/>'
        fd, fb = frame(n, i, shape, inner, "#5E5E5E", "#E4E4E4", 0, room=room, ratio=ratio)
        return defs + de + fe + fd, fb

    # ── sapphire ──────────────────────────────────────────────────────────

    SAPPHIRE = {"ratio": 0.225, "share": 0.50}

    def style_sapphire(n, c, d, i, shape="folder"):
        """After the WSM application icon: a sapphire-blue tile (vivid blue at the top, navy then
        violet at the bottom, a glow at the top left), a bright rim, the emblem in frosted glass,
        sky blue on its left and almost white on its right like the reference's face, a paler
        glass copy behind it, and a cyan orbit passing behind it and in front of it from 48 px.
        One look for the whole series: the icon's color is left out, as in the reference."""
        room, ratio = None, SAPPHIRE["ratio"]
        x, y, s, r = box(n, room, ratio)
        d = emblem(d, n, shape, SAPPHIRE["share"], room)
        if n <= 24:
            defs = grad(f"avg{i}", 0, y, 0, y + s, ((0, "#0C4CC0", None), (1, "#1A2C94", None)))
            de, be = paint_mono(d, n, i, "#EAF5FF")
            fd, fb = frame(n, i, shape, fill_rect(n, f"url(#avg{i})") + be, "#7FB8F2", "#8FE8FF", room=room, ratio=ratio)
            return defs + de + fd, fb
        defs = grad(f"avg{i}", 0, y, 0, y + s, ((0, "#0A4EC4", None), (0.45, "#003EB0", None), (0.80, "#0A2680", None),
                                                (1, "#1A2884", None)))
        inner = fill_rect(n, f"url(#avg{i})")
        x0, y0, x1, y1 = pixel_box(d)
        # an azure halo behind the emblem, the edges sunk into navy, light at the top left, violet at the bottom
        defs += radial(f"avh{i}", (x0 + x1) / 2, (y0 + y1) / 2, s * 0.48, ((0, "#1E8CFF", 0.60), (0.6, "#0E6AF0", 0.25), (1, "#0A50D0", 0)))
        defs += radial(f"avn{i}", n / 2, n * 0.48, s * 0.74, ((0, "#081C66", 0), (0.62, "#081C66", 0), (1, "#06124A", 0.85)))
        defs += radial(f"avb{i}", x + s * 0.10, y + s * 0.06, s * 0.50, ((0, "#4A9CF2", 0.70), (1, "#2F7CE0", 0)))
        defs += radial(f"avv{i}", x + s * 0.70, y + s * 1.04, s * 0.50, ((0, "#6A5CF0", 0.40), (1, "#5A4FE0", 0)))
        inner += "".join(fill_rect(n, f"url(#av{k}{i})") for k in "hnbv")
        rings_back = rings_front = ""
        if n >= 48:
            # measured on the reference: an ellipse as wide as the tile, tilted by 15 degrees,
            # its back half hidden behind the emblem, its front half a glass ribbon, thick at the
            # bottom and thin at its ends, with a bright lower edge, cyan on the left, violet on the right
            cx, cy = n / 2, y + s * 0.60
            ra, rb = s * 0.53, s * 0.21
            t = max(1.5, s * 0.05)
            ax, ay, bx, by = ra, rb + t / 2, ra * 0.975, rb - t / 2

            def band(sweep_out, sweep_in):
                return (f'M{num(-ax)},0 A{num(ax)},{num(ay)} 0 0 {sweep_out} {num(ax)},0 L{num(bx)},0 '
                        f'A{num(bx)},{num(by)} 0 0 {sweep_in} {num(-bx)},0 Z')

            defs += grad(f"avq{i}", -ra, 0, ra, 0, ((0, "#C8F8FF", 0.85), (0.40, "#6CD4FF", 0.62), (0.80, "#6F8CFF", 0.55),
                                                    (1, "#8C7CFF", 0.45)))
            defs += grad(f"avqe{i}", -ra, 0, ra, 0, ((0, "#F2FEFF", 1), (0.55, "#BDEFFF", 0.95), (1, "#A99CFF", 0.70)))
            edge = max(0.8, n * 0.007)
            front = (f'<path d="{band(0, 1)}" fill="url(#avq{i})"/>'
                     f'<path d="M{num(-ax)},0 A{num(ax)},{num(ay)} 0 0 0 {num(ax)},0" fill="none" '
                     f'stroke="url(#avqe{i})" stroke-width="{num(edge)}"/>')
            fg, glow = filtered(f"avqg{i}", front, f'<feGaussianBlur stdDeviation="{num(n * 0.010)}" result="b"/>'
                                                   f'<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>', "200%")
            defs += fg
            turn = f"translate({num(cx)} {num(cy)}) rotate(-15)"
            rings_back = f'<g transform="{turn}"><path d="{band(1, 0)}" fill="url(#avq{i})" opacity="0.18"/></g>'
            rings_front = f'<g transform="{turn}">{glow}</g>'
        inner += rings_back
        if n >= 48 and not d["pixel"]:
            o = n * 0.035
            db, bb = paint_mono(d, n, f"{i}b", "#6FB8F4")
            defs += db
            inner += f'<g transform="translate({num(o)} {num(-o)})" opacity="0.32">{bb}</g>'
        defs += grad(f"avo{i}", x0, 0, x1, 0, ((0, "#2E9CF0", None), (0.50, "#58BEF6", None), (0.56, "#DCEEFC", None),
                                               (1, "#F2F7FF", None)))
        de, be = paint_mono(d, n, i, f"url(#avo{i})")
        fe, be = drop(f"ave{i}", be, n, n * 0.016, n * 0.022, 0.45, "#061A5C")
        inner += f'<g opacity="0.96">{be}</g>' + rings_front
        e = max(1.0, n / 96)
        defs += grad(f"avr{i}", 0, y, 0, y + s, ((0, "#4C8EE8", 0.85), (0.12, "#2A60C8", 0.20), (0.85, "#1A2A80", 0.20),
                                                 (1, "#5A64E0", 0.90)))
        inner += f'<path d="{rounded(x + e / 2, y + e / 2, s - e, s - e, r - e / 2)}" fill="none" stroke="url(#avr{i})" stroke-width="{num(e)}"/>'
        fd, fb = frame(n, i, shape, inner, "#A9D6FA", "#8FE8FF", 0.35, room=room, ratio=ratio)
        return defs + de + fe + fd, fb

    return {
        "onyx": ("after the Factory app icon: near-black satin tile, brushed silver emblem, one look for "
                 "the series", style_onyx),
        "sapphire": ("after the WSM app icon: sapphire-blue tile, frosted two-tone glass emblem, cyan orbit, "
                     "one look for the series", style_sapphire),
        "liquidglass": ("thick tinted glass as iOS 26 draws it: partly transparent, a bright rim, white emblem "
                        "with colored fringes", style_liquidglass),
        "mica": ("Windows 11 acrylic: a dark frosted tile tinted with the color, fine grain, bright emblem", style_mica),
        "vitrail": ("stained glass: pieces of colored glass in black lead, the emblem in pale amber glass", style_vitrail),
        "dotmatrix": ("LED dot-matrix display: the emblem lit dot by dot on a black panel", style_dotmatrix),
        "neumorph": ("soft UI on the beige desktop: the tile in the background's color raised by two soft "
                     "shadows, the emblem pressed in", neumorph("neumorph")),
        "neumorphnight": ("soft UI on the dark File Explorer", neumorph("neumorphnight")),
        "origami": ("folded paper: a creased sheet, the emblem folded in four facets of the color", style_origami),
        "aurora": ("northern lights: veils of the color on a night tile, glowing white emblem", style_aurora),
        "comic": ("comic-book panel: thick black outline, flat color, dot-screen shadow, burst behind "
                  "the emblem", style_comic),
        "marble": ("veined marble tinted with the color, the emblem engraved and gilded", style_marble),
        "watercolor": ("a watercolor wash on grained paper, the emblem left white", style_watercolor),
        "carbon": ("woven carbon fiber, a rim of the color, brushed aluminium emblem", style_carbon),
        "glitch": ("cyberpunk glitch: neon emblem split into channels, shifted slices, scanlines", style_glitch),
        "synthwave": ("1980s synthwave: striped sun, perspective grid in the color, chrome emblem", style_synthwave),
        "sketch": ("pencil sketch on paper: trembling outline, hatching, a light wash of the color", style_sketch),
        "guilloche": ("banknote: guilloche rosettes, double frame, the emblem engraved in hatching", style_guilloche),
        "pcb": ("printed circuit board: solder mask of the color, traces and pads, gold emblem", style_pcb),
    }
