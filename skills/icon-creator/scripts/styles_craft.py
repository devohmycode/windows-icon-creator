"""Craft styles: ceramic, terminal, terminalamber, wood, leather, blueprint, glyphonly, isometric.
Materials of everyday objects (glazed tile, phosphor screen, marquetry, stitched leather, an
architect's plan) on the shared shapes, plus two without a tile: glyphonly (the emblem alone,
large, with a drop shadow) and isometric (the emblem rendered by Blender as a small object
standing on a plinth, seen in three-quarter view: emblem_3d.py render isometric).
Textures are added from 32 px and dropped below, where they would only blur.

folder_icons registers them with STYLES.update(make(globals())).
"""
import base64
import json
import math
import paths

ISO_FILL = 0.94             # share of the cell the rendered object covers
# styles without a tile give the emblem the whole cell: at small sizes they take the drawing made
# for a larger size (its pixel pattern stays sharp when only moved): style -> {size: drawing's size}
DRAWING_SIZE = {"glyphonly": {16: 24, 20: 24, 24: 32}, "isometric": {16: 24, 20: 24}}
_cache = {}


def _hash(*v) -> float:
    """A repeatable pseudo-random number in [0, 1)."""
    x = math.sin(sum(a * b for a, b in zip(v, (12.9898, 78.233, 37.719, 4.581)))) * 43758.5453
    return x - math.floor(x)


def view_render(view: str, name: str, color: str):
    """The Blender render of the icon's emblem in its color in one of emblem_3d's views
    (_source/blender/<view>/), as a data URI, or None."""
    if "icons" not in _cache:
        _cache["icons"] = json.loads((paths.root() / "_source" / "series.json").read_text(encoding="utf-8"))["icons"]
    entry = _cache["icons"].get(name)
    if not entry:
        return None
    path = paths.root() / "_source" / "blender" / view / f"{entry['emblem']}-{color.lstrip('#').upper()}.png"
    if not path.exists():
        return None
    if path not in _cache:
        _cache[path] = "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()
    return _cache[path]


def placer(ns: dict):
    """place(d, n, cx, cy, size) with folder_icons' helpers: shared by the styles without a
    tile (here) and the round styles (styles_round)."""
    pixel_box, num = ns["pixel_box"], ns["num"]

    def place(d, n, cx, cy, size):
        """The emblem centered on (cx, cy), its longer side `size`; a pixel pattern is enlarged by
        a whole factor only, and moves by whole pixels, to stay sharp."""
        x0, y0, x1, y1 = pixel_box(d)
        if d["pixel"]:
            k = max(1, int(size // max(x1 - x0, y1 - y0)))
            w, h = (x1 - x0) * k, (y1 - y0) * k
            tx, ty = round(cx - w / 2) - x0 * k, round(cy - h / 2) - y0 * k
            return {**d, "transform": f"translate({tx} {ty}) scale({k})", "scale": k, "tx": tx, "ty": ty}
        s = (d["scale"] if d["transform"] else 1.0) * size / max(x1 - x0, y1 - y0)
        bx0, by0, bx1, by1 = d["box"]
        tx, ty = cx - (bx0 + bx1) / 2 * s, cy - (by0 + by1) / 2 * s
        return {**d, "scale": s, "tx": tx, "ty": ty, "transform": f"translate({num(tx)} {num(ty)}) scale({num(s)})"}

    return place


def make(ns: dict) -> dict:
    carrier, paint_mono, tone, mix, rgba = ns["carrier"], ns["paint_mono"], ns["tone"], ns["mix"], ns["rgba"]
    face_of, filtered, num, rounded_rect = ns["face_of"], ns["filtered"], ns["num"], ns["rounded_rect"]
    pixel_box, STROKE_WIDTH = ns["pixel_box"], ns["STROKE_WIDTH"]
    place = placer(ns)

    def clipped(i, content):
        return f'<g clip-path="url(#clip{i})">{content}</g>'

    def shifted(content, dx, dy, opacity=None):
        op = f' opacity="{num(opacity)}"' if opacity is not None else ""
        return f'<g transform="translate({num(dx)} {num(dy)})"{op}>{content}</g>'

    def vgrad(ident, y0, y1, pairs):
        s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in pairs)
        return (f'<linearGradient id="{ident}" x1="0" y1="{num(y0)}" x2="0" y2="{num(y1)}" '
                f'gradientUnits="userSpaceOnUse">{s}</linearGradient>')

    # ── ceramic ───────────────────────────────────────────────────────────

    COBALT = ("#3467C8", "#173C86")

    def crackle(l, r, top, bottom, n):
        """A few fine branching cracks in the glaze, the same for every icon."""
        w, h, paths = r - l, bottom - top, []
        for k in range(7):
            x, y = l + w * (0.1 + 0.8 * _hash(k, 1)), top + h * (0.1 + 0.8 * _hash(k, 2))
            a = _hash(k, 3) * math.tau
            pts = [(x, y)]
            for s in range(4):
                a += (_hash(k, s, 4) - 0.5) * 1.6
                x, y = x + math.cos(a) * w * 0.11, y + math.sin(a) * h * 0.11
                pts.append((x, y))
            paths.append("M" + " L".join(f"{num(px)},{num(py)}" for px, py in pts))
        return (f'<path d="{" ".join(paths)}" fill="none" stroke="#8A7656" stroke-opacity="0.32" '
                f'stroke-width="{num(max(0.5, n / 300))}" stroke-linejoin="round"/>')

    def style_ceramic(n, c, d, i, shape="folder"):
        """Glazed faience tile: a cream face with a glossy highlight, an edge of fired biscuit,
        the emblem painted in cobalt blue (deeper where the glaze pools), a faint crackle from 64 px."""
        l, r, top, bottom, _ = face_of(shape, n)
        df, bf, d = carrier(shape, n, i, d, back="#CDBB98", front=("#FCF8EF", "#EEE3CD"),
                            stroke=("#9C8862", STROKE_WIDTH[n]), highlight="#FFFFFF" if n >= 32 else None,
                            flap=("#FFFFFF", "#E5D8BD"), light=(COBALT[1], None))
        extra = []
        if n >= 32:
            extra.append(f'<ellipse cx="{num(l + (r - l) * 0.28)}" cy="{num(top + (bottom - top) * 0.18)}" '
                         f'rx="{num((r - l) * 0.30)}" ry="{num((bottom - top) * 0.12)}" fill="#FFFFFF" opacity="0.55"/>')
        if n >= 64:
            extra.append(crackle(l, r, top, bottom, n))
        if extra:
            bf += clipped(i, "".join(extra))
        x0, y0, x1, y1 = pixel_box(d)
        grad = vgrad(f"cob{i}", y0, y1, ((0, COBALT[0]), (1, COBALT[1])))
        de, be = paint_mono(d, n, i, f"url(#cob{i})" if n >= 32 else COBALT[1])
        return df + grad + de, bf + be

    # ── terminal ──────────────────────────────────────────────────────────

    def terminal(phosphor, glow):
        def style_terminal(n, c, d, i, shape="folder"):
            """Phosphor screen: a black glass face in a dark bezel, the emblem glowing in one
            phosphor color (green or amber) with a halo from 48 px, crossed by scan lines from 32 px."""
            l, r, top, bottom, _ = face_of(shape, n)
            df, bf, d = carrier(shape, n, i, d, back="#252A26", front=("#121914", "#050806"),
                                stroke=("#454D47", STROKE_WIDTH[n]), highlight="#2C342E" if n >= 32 else None,
                                flap=("#3A423C", "#252A26"), light=(phosphor, glow))
            defs = ""
            if n >= 48:   # the faint light the tube gives off around the middle
                defs += (f'<radialGradient id="crt{i}" cx="{num(n / 2)}" cy="{num((top + bottom) / 2)}" r="{num(n * 0.5)}" '
                         f'gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{glow}" stop-opacity="0.16"/>'
                         f'<stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>')
                bf += clipped(i, f'<rect width="{n}" height="{n}" fill="url(#crt{i})"/>')
            de, be = paint_mono(d, n, i, phosphor, glow=(glow, 0.85) if n >= 48 else None)
            body = bf + be
            if n >= 32:
                p = 2 if n <= 64 else max(3, round(n / 40))
                defs += (f'<pattern id="scan{i}" width="{n}" height="{p}" patternUnits="userSpaceOnUse">'
                         f'<rect y="{p - max(1, p // 2)}" width="{n}" height="{max(1, p // 2)}" fill="#000000" opacity="0.38"/></pattern>')
                body += clipped(i, f'<rect x="0" y="{num(top)}" width="{n}" height="{num(bottom - top)}" fill="url(#scan{i})"/>')
            return df + defs + de, body
        return style_terminal

    # ── wood ──────────────────────────────────────────────────────────────

    def grain(l, r, top, bottom, n, color, seed):
        count = 5 if n < 48 else 7 if n < 64 else 9 if n < 96 else 13
        h, w, paths = bottom - top, r - l, []
        for k in range(count):
            y = top + h * (k + 0.3 + 0.4 * _hash(k, seed)) / count
            a1, a2 = (h / count) * (_hash(k, seed, 1) - 0.5) * 1.4, (h / count) * (_hash(k, seed, 2) - 0.5) * 1.4
            paths.append(f"M{num(l - 1)},{num(y)} C{num(l + w * 0.33)},{num(y + a1)} {num(l + w * 0.66)},{num(y + a2)} {num(r + 1)},{num(y + a1 * 0.5)}")
        width = max(0.6, n / 110)
        return (f'<path d="{" ".join(paths)}" fill="none" stroke="{color}" stroke-opacity="0.45" '
                f'stroke-width="{num(width)}"/>')

    WALNUT = ("#6E4424", "#47280F")

    def style_wood(n, c, d, i, shape="folder"):
        """Marquetry: a face of light maple with its grain from 32 px, a darker end-grain edge,
        the emblem inlaid in walnut, parted from the maple by a light line below from 32 px."""
        l, r, top, bottom, _ = face_of(shape, n)
        df, bf, d = carrier(shape, n, i, d, back="#B07D46", front=("#E8C690", "#D1A266"),
                            stroke=("#7A5128", STROKE_WIDTH[n]), highlight="#F4DDB0" if n >= 32 else None,
                            flap=("#F0D5A4", "#C9985C"), light=(WALNUT[1], None))
        if n >= 32:
            bf += clipped(i, grain(l, r, top, bottom, n, "#A8763F", 1))
        x0, y0, x1, y1 = pixel_box(d)
        grad = vgrad(f"wal{i}", y0, y1, ((0, WALNUT[0]), (1, WALNUT[1])))
        dm, bm = paint_mono(d, n, i, f"url(#wal{i})" if n >= 32 else WALNUT[1])
        if n >= 32 and not d["pixel"]:
            dl, bl = paint_mono(d, n, f"{i}l", "#F8E6C2")
            return df + grad + dl + dm, bf + shifted(bl, 0, max(1.0, n / 96), 0.8) + bm
        return df + grad + dm, bf + bm

    # ── leather ───────────────────────────────────────────────────────────

    def style_leather(n, c, d, i, shape="folder"):
        """Stitched leather: a dark face tanned in the color, a fine grain from 48 px, a cream
        saddle stitch along the edge from 32 px, the emblem embossed (lit above, shaded below)."""
        l, r, top, bottom, _ = face_of(shape, n)
        thread = "#E9DCC0"
        df, bf, d = carrier(shape, n, i, d, back=tone(c, L=0.24, chroma=0.5),
                            front=(tone(c, L=0.38, chroma=0.55), tone(c, L=0.29, chroma=0.55)),
                            stroke=(tone(c, L=0.18, chroma=0.4), STROKE_WIDTH[n]),
                            flap=(tone(c, L=0.46, chroma=0.5), tone(c, L=0.34, chroma=0.5)), light=(thread, None))
        defs, extra = "", []
        if n >= 48:
            defs += (f'<filter id="lgr{i}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" '
                     f'baseFrequency="{num(1.6 * 48 / n)}" numOctaves="2" seed="11"/>'
                     f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.22 0"/></filter>')
            extra.append(f'<rect width="{n}" height="{n}" filter="url(#lgr{i})"/>')
        if n >= 32:
            k = STROKE_WIDTH[n] + max(1.5, n / 18)
            rad = max(1.0, (bottom - top) * 0.13)
            dash = max(1.6, n / 30)
            extra.append(f'<path d="{rounded_rect(l + k, top + k, r - k, bottom - k, rad, rad)}" fill="none" '
                         f'stroke="{thread}" stroke-width="{num(max(1.0, n / 80))}" '
                         f'stroke-dasharray="{num(dash)} {num(dash * 0.7)}" stroke-linecap="round" opacity="0.9"/>')
        if extra:
            bf += clipped(i, "".join(extra))
        if n >= 32 and not d["pixel"]:
            o = max(1.0, n / 64)
            ds, bs = paint_mono(d, n, f"{i}s", tone(c, L=0.12, chroma=0.4))
            dh, bh = paint_mono(d, n, f"{i}h", tone(c, L=0.78, chroma=0.35))
            dm, bm = paint_mono(d, n, i, tone(c, L=0.56, chroma=0.5))
            return defs + df + ds + dh + dm, bf + shifted(bs, o * 0.5, o, 0.9) + shifted(bh, 0, -o * 0.6, 0.7) + bm
        de, be = paint_mono(d, n, i, tone(c, L=0.72, chroma=0.4))
        return defs + df + de, bf + be

    # ── blueprint ─────────────────────────────────────────────────────────

    def style_blueprint(n, c, d, i, shape="folder"):
        """Architect's blueprint: a deep blue sheet with a fine white grid from 32 px, the emblem
        drawn as a white outline over a pale wash (a solid white emblem up to 24 px), dimension
        lines with end ticks from 48 px."""
        l, r, top, bottom, _ = face_of(shape, n)
        df, bf, d = carrier(shape, n, i, d, back="#164A8A", front=("#2364B4", "#184F94"),
                            stroke=("#0F3A70", STROKE_WIDTH[n]), flap=("#5C8FD0", "#2A65AE"),
                            light=("#FFFFFF", None))
        defs = ""
        if n >= 32:
            s = round(n / 8) if n <= 64 else n / 8
            w = 1 if n <= 96 else n / 128
            defs += (f'<pattern id="bpg{i}" width="{num(s)}" height="{num(s)}" patternUnits="userSpaceOnUse" '
                     f'patternTransform="translate({num(l)} {num(top)})"><rect width="{num(s)}" height="{num(w)}" fill="#FFFFFF"/>'
                     f'<rect width="{num(w)}" height="{num(s)}" fill="#FFFFFF"/></pattern>')
            bf += clipped(i, f'<rect width="{n}" height="{n}" fill="url(#bpg{i})" opacity="0.13"/>')
        if n <= 24 or d["pixel"]:
            de, be = paint_mono(d, n, i, "#FFFFFF")
            return df + defs + de, bf + be
        line = max(1.0, n / 44)
        dw, bw = paint_mono(d, n, f"{i}w", "#FFFFFF")
        do, bo = paint_mono(d, n, i, "#FFFFFF")
        fo, bo = filtered(f"bpo{i}", bo, f'<feMorphology in="SourceAlpha" operator="erode" radius="{num(line)}" result="e"/>'
                                         f'<feComposite in="SourceGraphic" in2="e" operator="out"/>')
        body = bf + f'<g opacity="0.16">{bw}</g>' + bo
        if n >= 48:
            x0, y0, x1, y1 = pixel_box(d)
            t = max(1.0, round(n / 48)) if n <= 64 else n / 64
            tick = max(3.0, n / 14)
            gap = max(3.0, n / 14)
            yb = min(bottom - tick / 2 - 1, y1 + gap)
            if n <= 64:
                x0, x1, yb = round(x0), round(x1), round(yb)
            dims = [f'<rect x="{num(x0)}" y="{num(yb)}" width="{num(x1 - x0)}" height="{num(t)}"/>',
                    f'<rect x="{num(x0)}" y="{num(yb - tick / 2)}" width="{num(t)}" height="{num(tick)}"/>',
                    f'<rect x="{num(x1 - t)}" y="{num(yb - tick / 2)}" width="{num(t)}" height="{num(tick)}"/>']
            if n >= 96 and r - x1 > gap * 1.5:
                xr = x1 + gap
                dims += [f'<rect x="{num(xr)}" y="{num(y0)}" width="{num(t)}" height="{num(y1 - y0)}"/>',
                         f'<rect x="{num(xr - tick / 2)}" y="{num(y0)}" width="{num(tick)}" height="{num(t)}"/>',
                         f'<rect x="{num(xr - tick / 2)}" y="{num(y1 - t)}" width="{num(tick)}" height="{num(t)}"/>']
            body += clipped(i, f'<g fill="#FFFFFF" opacity="0.7">{"".join(dims)}</g>')
        return df + defs + dw + do + fo, body

    # ── glyphonly ─────────────────────────────────────────────────────────

    def style_glyphonly(n, c, d, i, shape="folder"):
        """No carrier at all: the emblem alone, as large as the cell allows, in a mid tone of the
        color (it must hold on a light wallpaper and on a dark File Explorer), a darker rim from
        32 px and a drop shadow from 32 px."""
        d = place(d, n, n / 2, n / 2, n * (0.84 if n >= 32 else 0.92))
        x0, y0, x1, y1 = pixel_box(d)
        top, bottom = tone(c, L=0.70, chroma=1.25), tone(c, L=0.52, chroma=1.3)
        grad = (f'<linearGradient id="gly{i}" x1="{num(x0)}" y1="{num(y0)}" x2="{num(x1)}" y2="{num(y1)}" '
                f'gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')
        de, be = paint_mono(d, n, i, f"url(#gly{i})" if n >= 24 else tone(c, L=0.58, chroma=1.3))
        if n < 32:
            return grad + de, be
        rim = tone(c, L=0.32, chroma=1.0)
        grow = max(0.75, n / 64)
        fd, body = filtered(f"glr{i}", be,
                            f'<feMorphology in="SourceAlpha" operator="dilate" radius="{num(grow)}" result="g"/>'
                            f'<feFlood flood-color="{rim}"/><feComposite in2="g" operator="in" result="rim"/>'
                            f'<feMerge><feMergeNode in="rim"/><feMergeNode in="SourceGraphic"/></feMerge>', "130%")
        fs, body = filtered(f"gls{i}", body, f'<feDropShadow dx="0" dy="{num(n / 40)}" stdDeviation="{num(n / 48)}" '
                                             f'flood-color="#000000" flood-opacity="0.45"/>', "140%")
        return grad + de + fd + fs, body

    # ── isometric ─────────────────────────────────────────────────────────

    def flat_object(n, c, d, i):
        """The isometric object drawn flat for small sizes (and emblems without a render): a slab
        of the plinth's color below, the emblem in the color standing on it, seen from the front."""
        slab_top, slab_bottom = round(n * 0.74), n - max(1, round(n / 16))
        m = max(1, round(n / 16))
        slab = (f'<rect x="{m}" y="{slab_top}" width="{n - 2 * m}" height="{slab_bottom - slab_top}" '
                f'rx="{num(max(1.0, n / 16))}" fill="{tone(c, L=0.32, chroma=0.6)}"/>'
                f'<rect x="{m}" y="{slab_top}" width="{n - 2 * m}" height="{max(1, round(n / 24))}" '
                f'fill="{tone(c, L=0.48, chroma=0.6)}"/>')
        d = place(d, n, n / 2, (slab_top + 1) / 2, min(n * 0.70, slab_top + 1))
        de, be = paint_mono(d, n, i, tone(c, L=0.60, chroma=1.2))
        return de, slab + be

    def style_isometric(n, c, d, i, shape="folder"):
        """A small object in three-quarter view: the emblem rendered by Blender in glossy plastic of
        the color, standing on a dark plinth (emblem_3d.py render isometric); drawn flat, from the
        front, at 24 px and below and where there is no render (emblems drawn with strokes)."""
        art = view_render("iso", d.get("icon", ""), c)
        if art is None or n <= 24:
            return flat_object(n, c, d, i)
        s = n * ISO_FILL
        img = f'<image href="{art}" x="{num((n - s) / 2)}" y="{num((n - s) / 2)}" width="{num(s)}" height="{num(s)}"/>'
        fs, img = filtered(f"iso{i}", img, f'<feDropShadow dx="0" dy="{num(n / 64)}" stdDeviation="{num(n / 80)}" '
                                           f'flood-color="#000000" flood-opacity="0.40"/>', "130%")
        return fs, img

    return {
        "ceramic": ("glazed faience tile: cream face, emblem painted in cobalt blue, faint crackle", style_ceramic),
        "terminal": ("phosphor screen: black glass, green glowing emblem, scan lines", terminal("#6BFF95", "#1FD65F")),
        "terminalamber": ("phosphor screen in amber: black glass, amber glowing emblem, scan lines",
                          terminal("#FFC24D", "#FF9A1F")),
        "wood": ("marquetry: light maple with its grain, emblem inlaid in walnut", style_wood),
        "leather": ("stitched leather tanned in the color, cream saddle stitch, embossed emblem", style_leather),
        "blueprint": ("architect's blueprint: blue sheet, fine grid, white outlined emblem, dimension lines",
                      style_blueprint),
        "glyphonly": ("no tile: the emblem alone, large, in the color with a darker rim and a drop shadow",
                      style_glyphonly),
        "isometric": ("a small glossy object on a plinth in three-quarter view, rendered by Blender", style_isometric),
    }
