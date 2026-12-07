"""Seven "material" styles: papercut, enamel, chrome, holo, halftone, lowpoly, patch. Each draws
every shape (folder, tile, file, drive) through folder_icons' carrier() and paints the emblem with
its paint_* functions; effects are added from 32 px and dropped below, where they would only blur.

folder_icons registers them with STYLES.update(make(globals())): the helpers come from its
namespace, so this module imports nothing from it (no circular import).
"""
import math


def make(ns: dict) -> dict:
    carrier, paint_mono, paint_color = ns["carrier"], ns["paint_mono"], ns["paint_color"]
    tone, mix, hued, rgba = ns["tone"], ns["mix"], ns["hued"], ns["rgba"]
    face_of, filtered, num, rounded_rect = ns["face_of"], ns["filtered"], ns["num"], ns["rounded_rect"]
    STROKE_WIDTH, DRIVE_GEOMETRY = ns["STROKE_WIDTH"], ns["DRIVE_GEOMETRY"]

    def clipped(i, content):
        """Content kept inside the face of the shape (clip set by carrier)."""
        return f'<g clip-path="url(#clip{i})">{content}</g>'

    def led(shape, n, color):
        """The drive's light again, on top of a style's own face effects."""
        if shape != "drive":
            return ""
        lx, ly, side = DRIVE_GEOMETRY[n][4]
        return (f'<rect x="{lx}" y="{ly}" width="{side}" height="{side}" '
                f'rx="{num(side / 2 if n >= 32 else 0)}" fill="{color}"/>')

    def stops(ident, x1, y1, x2, y2, pairs):
        s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in pairs)
        return (f'<linearGradient id="{ident}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}" '
                f'gradientUnits="userSpaceOnUse">{s}</linearGradient>')

    # ── papercut ──────────────────────────────────────────────────────────

    def style_papercut(n, c, d, i, shape="folder"):
        """Stacked paper: the face is two or three sheets of the color, each smaller and lighter,
        lifted by short soft shadows; the emblem is cut through them (darker, light edge below);
        faint paper grain from 64 px."""
        l, r, top, bottom, _ = face_of(shape, n)
        df, bf, d = carrier(shape, n, i, d, back=tone(c, L=0.46), front=tone(c, L=0.58),
                            light=("#FFFFFF", None))
        layers = 3 if n >= 32 else 2
        step = max(1.0, round(n / 22))
        extra, shadow_defs = [], ""
        if n >= 32:
            shadow_defs = (f'<filter id="pcs{i}" x="-10%" y="-10%" width="120%" height="130%" color-interpolation-filters="sRGB">'
                           f'<feDropShadow dx="0" dy="{num(max(1.0, n / 64))}" stdDeviation="{num(n / 96)}" '
                           f'flood-color="#000000" flood-opacity="0.35"/></filter>')
        for k in range(1, layers):
            inset = step * k
            rad = max(1.0, (bottom - top) * 0.12)
            sheet = (f'<path d="{rounded_rect(l + inset, top + inset, r - inset, bottom - inset * 0.6, rad, rad)}" '
                     f'fill="{tone(c, L=0.58 + 0.09 * k)}"/>')
            extra.append(f'<g filter="url(#pcs{i})">{sheet}</g>' if n >= 32 else sheet)
        if n >= 64:
            shadow_defs += (f'<filter id="pcg{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" '
                            f'baseFrequency="{num(2.2 / max(1, n / 64))}" numOctaves="2" seed="3"/>'
                            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.10 0"/></filter>')
            extra.append(f'<rect width="{n}" height="{n}" filter="url(#pcg{i})"/>')
        bf += clipped(i, "".join(extra)) + led(shape, n, "#FFFFFF")
        cut = tone(c, L=0.36)
        if n >= 32 and not d["pixel"]:
            dl, bl = paint_mono(d, n, f"{i}l", rgba("#FFFFFF", 0.7))
            bl = f'<g transform="translate(0 {num(max(1.0, n / 128))})">{bl}</g>'
            dm, bm = paint_mono(d, n, i, cut)
            return shadow_defs + df + dl + dm, bf + bl + bm
        de, be = paint_mono(d, n, i, cut)
        return shadow_defs + df + de, bf + be

    # ── enamel ────────────────────────────────────────────────────────────

    ENAMEL_LINE = {16: 1, 20: 1, 24: 1, 32: 2, 40: 2, 48: 2, 64: 3, 96: 4, 256: 8}

    def style_enamel(n, c, d, i, shape="folder"):
        """Enamel pin: flat enamel colors held by raised gold lines (outline of the shape and of
        the emblem), one glossy highlight on the epoxy; a flat gold line below 32 px."""
        l, r, top, bottom, _ = face_of(shape, n)
        metal = (stops(f"gold{i}", 0, 0, 0, n, ((0, "#FFF1B8"), (0.45, "#E2B53E"), (0.55, "#B98A1C"), (1, "#F5D77A")))
                 if n >= 32 else "")
        line = f"url(#gold{i})" if n >= 32 else "#C99A2E"
        df, bf, d = carrier(shape, n, i, d, back=tone(c, L=0.46, chroma=1.1), front=tone(c, L=0.60, chroma=1.1),
                            stroke=(line, ENAMEL_LINE[n]), light=("#FFF1B8", None))
        if n >= 32:
            w, h = (r - l) * 0.34, (bottom - top) * 0.22
            bf += clipped(i, f'<ellipse cx="{num(l + (r - l) * 0.3)}" cy="{num(top + (bottom - top) * 0.22)}" '
                             f'rx="{num(w)}" ry="{num(h)}" fill="#FFFFFF" opacity="0.28"/>')
        de, be = paint_mono(d, n, i, line)
        defs, body = metal + df + de, bf + be
        if n >= 32 and not d["pixel"]:
            # the emblem's metal sits on a dark seat so that it reads on the light enamel
            ds, bs = paint_mono(d, n, f"{i}s", tone(c, L=0.30))
            bs = f'<g transform="translate({num(max(1.0, n / 96))} {num(max(1.0, n / 96))})">{bs}</g>'
            defs, body = metal + df + ds + de, bf + bs + be
        # a dark bronze edge outside the gold line: gold alone fades on a light wallpaper
        grow = max(0.75, n / 64)
        fd, body = filtered(f"enm{i}", body, f'<feMorphology in="SourceAlpha" operator="dilate" radius="{num(grow)}" result="g"/>'
                                             f'<feFlood flood-color="#4A3710"/><feComposite in2="g" operator="in" result="e"/>'
                                             f'<feMerge><feMergeNode in="e"/><feMergeNode in="SourceGraphic"/></feMerge>', "125%")
        return defs + fd, body

    # ── chrome ────────────────────────────────────────────────────────────

    def style_chrome(n, c, d, i, shape="folder"):
        """Y2K chrome: silver body with hard reflection bands and a sharp horizon, thin dark outline,
        a diagonal glint from 32 px; the category color goes to the emblem."""
        l, r, top, bottom, _ = face_of(shape, n)
        h = bottom - top
        front = stops(f"chr{i}", 0, top, 0, bottom, ((0, "#FFFFFF"), (0.42, "#C9CED6"), (0.5, "#5E646D"),
                                                         (0.56, "#8C929B"), (1, "#EEF1F4")))
        back = stops(f"chrb{i}", 0, 0, 0, n, ((0, "#D9DDE2"), (0.5, "#7D838C"), (1, "#3E434A")))
        df, bf, d = carrier(shape, n, i, d, back=f"url(#chrb{i})", front=f"url(#chr{i})",
                            stroke=("#24272C", STROKE_WIDTH[n]), light=(tone(c, L=0.70, chroma=1.2), None))
        if n >= 32:
            x0, x1 = l + (r - l) * 0.55, l + (r - l) * 0.68
            bf += clipped(i, f'<polygon points="{num(x0)},{num(top)} {num(x1)},{num(top)} {num(x1 - h * 0.5)},{num(bottom)} '
                             f'{num(x0 - h * 0.5)},{num(bottom)}" fill="#FFFFFF" opacity="0.45"/>')
        de, be = paint_color(d, n, i, tone(c, L=0.72, chroma=1.25), tone(c, L=0.46, chroma=1.3), "#FFFFFF",
                             shadow="#000000")
        return front + back + df + de, bf + be

    # ── holo ──────────────────────────────────────────────────────────────

    def style_holo(n, c, d, i, shape="folder"):
        """Holographic foil: a pastel rainbow across the face (pink, cyan, lilac, yellow), a white
        shimmer band from 32 px, a darker rim so that the pale body holds on light wallpapers, the emblem in
        a mid-dark tone of the color."""
        l, r, top, bottom, _ = face_of(shape, n)
        foil = stops(f"holo{i}", l, top, r, bottom, ((0, "#FFC2EC"), (0.33, "#B8F2FF"), (0.66, "#DCCBFF"), (1, "#FFF1B8")))
        back = stops(f"holob{i}", 0, 0, n, n, ((0, "#E9B8F5"), (1, "#9FD9F2")))
        rim = hued(c, 0, L=0.42, chroma=0.7)
        df, bf, d = carrier(shape, n, i, d, back=f"url(#holob{i})", front=f"url(#holo{i})",
                            stroke=(rim, STROKE_WIDTH[n]), light=(tone(c, L=0.45, chroma=1.2), None))
        extra = ""
        if n >= 32:
            extra = stops(f"shim{i}", l, top, r, bottom, ((0, "rgba(255,255,255,0)"), (0.45, "rgba(255,255,255,0)"),
                                                          (0.5, "rgba(255,255,255,0.75)"), (0.55, "rgba(255,255,255,0)"),
                                                          (1, "rgba(255,255,255,0)")))
            bf += clipped(i, f'<rect width="{n}" height="{n}" fill="url(#shim{i})"/>')
        de, be = paint_mono(d, n, i, tone(c, L=0.40, chroma=1.2), shadow=(rgba("#FFFFFF", 1), 0.6))
        return foil + back + extra + df + de, bf + be

    # ── halftone ──────────────────────────────────────────────────────────

    def style_halftone(n, c, d, i, shape="folder"):
        """Risograph: two inks, the color and a dark key; a dot screen shading the lower face from
        32 px, the emblem in paper color with its dark ink printed slightly off register."""
        l, r, top, bottom, _ = face_of(shape, n)
        ink = hued(c, 15, L=0.26, chroma=0.6)
        df, bf, d = carrier(shape, n, i, d, back=tone(c, L=0.50, chroma=1.2), front=tone(c, L=0.66, chroma=1.2),
                            stroke=(ink, STROKE_WIDTH[n]), light=("#FFF6E3", None))
        defs = ""
        if n >= 32:
            s = max(3.0, n / 14)
            defs = (f'<pattern id="dot{i}" width="{num(s)}" height="{num(s)}" patternUnits="userSpaceOnUse">'
                    f'<circle cx="{num(s / 2)}" cy="{num(s / 2)}" r="{num(s * 0.3)}" fill="{ink}"/></pattern>'
                    f'<linearGradient id="dotm{i}" x1="0" y1="{num(top)}" x2="0" y2="{num(bottom)}" gradientUnits="userSpaceOnUse">'
                    f'<stop offset="0.35" stop-color="#000000"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
                    f'<mask id="dotk{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{n}" height="{n}">'
                    f'<rect width="{n}" height="{n}" fill="url(#dotm{i})"/></mask>')
            bf += clipped(i, f'<rect width="{n}" height="{n}" fill="url(#dot{i})" mask="url(#dotk{i})" opacity="0.45"/>')
            bf += led(shape, n, "#FFF6E3")
        if n >= 24 and not d["pixel"]:
            o = max(1.0, round(n / 48))
            dk, bk = paint_mono(d, n, f"{i}k", ink)
            bk = f'<g transform="translate({num(o)} {num(o)})" opacity="0.85">{bk}</g>'
            dp, bp = paint_mono(d, n, i, "#FFF6E3")
            return defs + df + dk + dp, bf + bk + bp
        de, be = paint_mono(d, n, i, "#FFF6E3")
        return defs + df + de, bf + be

    # ── lowpoly ───────────────────────────────────────────────────────────

    def facets(l, r, top, bottom, cols, rows, seed):
        """Triangles covering the box: a grid whose inner points are moved a little (always the
        same way for a given seed), each cell cut along a diagonal."""
        def jitter(x, y, k):
            v = math.sin(x * 12.9898 + y * 78.233 + seed * 3.7 + k) * 43758.5453
            return v - math.floor(v) - 0.5
        pts = {}
        for a in range(cols + 1):
            for b in range(rows + 1):
                x = l + (r - l) * a / cols
                y = top + (bottom - top) * b / rows
                if 0 < a < cols:
                    x += jitter(a, b, 1) * (r - l) / cols * 0.5
                if 0 < b < rows:
                    y += jitter(a, b, 2) * (bottom - top) / rows * 0.5
                pts[a, b] = (x, y)
        tris = []
        for a in range(cols):
            for b in range(rows):
                p, q, s, t = pts[a, b], pts[a + 1, b], pts[a + 1, b + 1], pts[a, b + 1]
                if (a + b) % 2:
                    tris += [(p, q, s), (p, s, t)]
                else:
                    tris += [(p, q, t), (q, s, t)]
        return tris

    def style_lowpoly(n, c, d, i, shape="folder"):
        """Low-poly: the face cut into flat triangles of slightly different lightness, lighter
        towards the top left (3 to 5 large facets at 16 px), thin seams from 64 px; white emblem."""
        l, r, top, bottom, _ = face_of(shape, n)
        df, bf, d = carrier(shape, n, i, d, back=tone(c, L=0.44, chroma=1.1), front=tone(c, L=0.60, chroma=1.1),
                            light=("#FFFFFF", None))
        cols, rows = (2, 1) if n < 32 else (3, 2) if n < 64 else (4, 3) if n < 256 else (6, 4)
        polys = []
        for p, q, s in facets(l, r, top, bottom, cols, rows, seed=7):
            cx, cy = (p[0] + q[0] + s[0]) / 3, (p[1] + q[1] + s[1]) / 3
            lift = 0.10 * (1 - (cx - l) / (r - l)) + 0.10 * (1 - (cy - top) / (bottom - top))
            wobble = 0.035 * math.sin(cx * 0.9 + cy * 1.7)
            seam = f' stroke="{tone(c, L=0.54)}" stroke-width="{num(n / 256)}"' if n >= 64 else ""
            polys.append(f'<polygon points="{num(p[0])},{num(p[1])} {num(q[0])},{num(q[1])} {num(s[0])},{num(s[1])}" '
                         f'fill="{tone(c, L=0.54 + lift + wobble, chroma=1.1)}"{seam}/>')
        bf += clipped(i, "".join(polys)) + led(shape, n, "#FFFFFF")
        de, be = paint_mono(d, n, i, "#FFFFFF", shadow=(tone(c, L=0.25), 0.35))
        return df + de, bf + be

    # ── patch ─────────────────────────────────────────────────────────────

    PATCH_EDGE = {16: 1, 20: 1, 24: 2, 32: 2, 40: 3, 48: 3, 64: 4, 96: 6, 256: 14}

    def style_patch(n, c, d, i, shape="folder"):
        """Embroidered patch: a thick raised edge in a darker thread, a fine diagonal thread
        texture and a dashed stitch line inset from the edge from 40 px, the emblem in light
        satin thread; a solid edge and flat fill below."""
        l, r, top, bottom, _ = face_of(shape, n)
        edge = tone(c, L=0.30, chroma=0.9)
        thread = tone(c, L=0.93, chroma=0.35)
        df, bf, d = carrier(shape, n, i, d, back=tone(c, L=0.42, chroma=1.0), front=tone(c, L=0.56, chroma=1.05),
                            stroke=(edge, PATCH_EDGE[n]), light=(thread, None))
        defs, extra = "", []
        if n >= 32:
            s = max(2.0, n / 40)
            defs = (f'<pattern id="twill{i}" width="{num(s)}" height="{num(s)}" patternUnits="userSpaceOnUse" '
                    f'patternTransform="rotate(45)"><rect width="{num(s / 2)}" height="{num(s)}" fill="#FFFFFF" opacity="0.10"/>'
                    f'<rect x="{num(s / 2)}" width="{num(s / 2)}" height="{num(s)}" fill="#000000" opacity="0.08"/></pattern>')
            extra.append(f'<rect width="{n}" height="{n}" fill="url(#twill{i})"/>')
        if n >= 40:
            k = PATCH_EDGE[n] + max(1.5, n / 28)
            rad = max(1.0, (bottom - top) * 0.10)
            dash = max(1.5, n / 40)
            extra.append(f'<path d="{rounded_rect(l + k, top + k, r - k, bottom - k, rad, rad)}" fill="none" '
                         f'stroke="{thread}" stroke-width="{num(max(1.0, n / 96))}" stroke-dasharray="{num(dash)} {num(dash * 0.8)}" '
                         f'stroke-linecap="round" opacity="0.85"/>')
        if extra:
            bf += clipped(i, "".join(extra)) + led(shape, n, thread)
        de, be = paint_mono(d, n, i, thread, shadow=(tone(c, L=0.2), 0.45))
        return defs + df + de, bf + be

    return {
        "papercut": ("stacked paper sheets lifted by short shadows, emblem cut through them", style_papercut),
        "enamel": ("enamel pin: flat enamel held by raised gold lines, one glossy highlight", style_enamel),
        "chrome": ("Y2K polished silver with hard reflection bands, emblem in the color", style_chrome),
        "holo": ("holographic pastel foil with a shimmer band and a darker rim", style_holo),
        "halftone": ("risograph: two inks, a dot screen, the emblem printed off register", style_halftone),
        "lowpoly": ("flat triangles of slightly different lightness, lit from the top left", style_lowpoly),
        "patch": ("embroidered patch: raised thread edge, twill texture, stitched line, satin emblem", style_patch),
    }
