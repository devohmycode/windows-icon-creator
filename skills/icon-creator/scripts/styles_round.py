"""Round styles: badge, button, coin, orb. Every icon is a disc that touches the edges of its
cell (a disc covers about a fifth less than a square tile of the same width, so it may not lose
more). Folders and applications are the disc alone; a file keeps a mark of its sheet, the
disc's top-right cut off and folded down in front of it; a drive keeps its light, a small dot at
the bottom right of the disc. Effects are added from 32 px and dropped below.

folder_icons registers them with STYLES.update(make(globals())).
"""
import math

from styles_captiva import RENDER_FILL, art_path, art_uri, windows_accent
from styles_craft import placer, view_render

FOLD = 0.60                 # distance of the file's fold line from the center, as a share of the radius
LED_AT = 0.78               # distance of the drive's light from the center, as a share of the radius
EMBLEM = 0.50               # the emblem's longer side, as a share of the cell
COIN_EMBLEM = 0.44          # smaller inside a coin's rim: at 0.50 wide emblems looked crammed in


def make(ns: dict) -> dict:
    paint_mono, tone, mix, rgba = ns["paint_mono"], ns["tone"], ns["mix"], ns["rgba"]
    filtered, num, pixel_box = ns["filtered"], ns["num"], ns["pixel_box"]
    place = placer(ns)
    k2 = math.sqrt(0.5)

    def radius(n):
        return n / 2 - (0.5 if n <= 24 else n / 48)   # room for the shadow from 32 px

    def outline(n, r, shape, R):
        """The disc of radius r (centered in the cell); a file's is cut along its fold line, at
        FOLD * R from the center, perpendicular to the top-right diagonal."""
        c = n / 2
        if shape != "file":
            return (f"M{num(c - r)},{num(c)} A{num(r)},{num(r)} 0 1 0 {num(c + r)},{num(c)} "
                    f"A{num(r)},{num(r)} 0 1 0 {num(c - r)},{num(c)} Z")
        t = FOLD * R
        s = math.sqrt(max(0.0, r * r - t * t))
        ax, ay = c + t * k2 - s * k2, c - t * k2 - s * k2
        bx, by = c + t * k2 + s * k2, c - t * k2 + s * k2
        return f"M{num(ax)},{num(ay)} A{num(r)},{num(r)} 0 1 0 {num(bx)},{num(by)} Z"

    def flap_path(n, R):
        """The cut-off cap folded down in front of the disc: bounded by the fold line and the
        cap's arc mirrored across it."""
        c, t = n / 2, FOLD * R
        s = math.sqrt(R * R - t * t)
        ax, ay = c + t * k2 - s * k2, c - t * k2 - s * k2
        bx, by = c + t * k2 + s * k2, c - t * k2 + s * k2
        return f"M{num(ax)},{num(ay)} A{num(R)},{num(R)} 0 0 0 {num(bx)},{num(by)} Z"

    def circle(n, r, fill, extra=""):
        return f'<circle cx="{num(n / 2)}" cy="{num(n / 2)}" r="{num(r)}" fill="{fill}"{extra}/>'

    def radial(ident, cx, cy, r, pairs):
        s = "".join(f'<stop offset="{o}" stop-color="{c}"{"" if a is None else f" stop-opacity=\"{a}\""}/>'
                    for o, c, a in pairs)
        return (f'<radialGradient id="{ident}" cx="{num(cx)}" cy="{num(cy)}" r="{num(r)}" '
                f'gradientUnits="userSpaceOnUse">{s}</radialGradient>')

    def linear(ident, x1, y1, x2, y2, pairs):
        s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in pairs)
        return (f'<linearGradient id="{ident}" x1="{num(x1)}" y1="{num(y1)}" x2="{num(x2)}" y2="{num(y2)}" '
                f'gradientUnits="userSpaceOnUse">{s}</linearGradient>')

    def emblem(d, n, shape, share=EMBLEM):
        c = n / 2
        dx = -n * 0.03 if shape == "file" else 0
        return place(d, n, c + dx, c - dx, n * share)

    def framed(n, i, shape, defs, inner, edge, flap, led, halo=None):
        """The disc's layers kept inside its outline, its edge line, the file's folded cap, the
        drive's light, and a soft shadow under the whole from 32 px."""
        R = radius(n)
        e = 1.0 if n <= 48 else n / 48
        clip = f'<clipPath id="rdc{i}"><path d="{outline(n, R, shape, R)}"/></clipPath>'
        body = (f'<g clip-path="url(#rdc{i})">{inner}</g>'
                f'<path d="{outline(n, R - e / 2, shape, R)}" fill="none" stroke="{edge}" stroke-width="{num(e)}"/>')
        if shape == "file":
            fp = f'<path d="{flap_path(n, R - e / 2)}" fill="{flap}" stroke="{edge}" stroke-width="{num(e)}" stroke-linejoin="round"/>'
            if n >= 32:
                fd, fp = filtered(f"rdf{i}", fp, f'<feDropShadow dx="{num(-n / 96)}" dy="{num(n / 96)}" stdDeviation="{num(n / 96)}" '
                                                 f'flood-color="#000000" flood-opacity="0.35"/>', "150%")
                defs += fd
            body += fp
        if shape == "drive":
            lx = ly = n / 2 + LED_AT * R * k2
            lr = max(1.0, n / 22)
            if n <= 24:
                lx, ly, lr = round(lx), round(ly), 1.0
            if halo and n >= 48:
                defs += radial(f"rdl{i}", lx, ly, lr * 3, ((0, halo, 0.7), (1, halo, 0)))
                body += f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(lr * 3)}" fill="url(#rdl{i})"/>'
            if n <= 24:   # a whole pixel square: a ringed dot of 2 px turns grey
                body += f'<rect x="{num(lx - 1)}" y="{num(ly - 1)}" width="2" height="2" fill="{led}"/>'
            else:
                body += (f'<circle cx="{num(lx)}" cy="{num(ly)}" r="{num(lr)}" fill="{led}" '
                         f'stroke="{edge}" stroke-width="{num(max(0.5, lr / 3))}"/>')
        if n >= 32:
            fs, body = filtered(f"rds{i}", body, f'<feDropShadow dx="0" dy="{num(n / 64)}" stdDeviation="{num(n / 64)}" '
                                                 f'flood-color="#000000" flood-opacity="0.35"/>', "130%")
            defs += fs
        return defs + clip, body

    def gloss(n, i, R, strength):
        """A glossy highlight over the top of the disc, fading downwards."""
        c = n / 2
        g = linear(f"rdg{i}", 0, c - R, 0, c, (("0", rgba("#FFFFFF", strength)), ("1", rgba("#FFFFFF", 0))))
        return g, (f'<ellipse cx="{num(c)}" cy="{num(c - R * 0.45)}" rx="{num(R * 0.66)}" ry="{num(R * 0.42)}" '
                   f'fill="url(#rdg{i})"/>')

    # ── badge ─────────────────────────────────────────────────────────────

    def style_badge(n, c, d, i, shape="folder"):
        """Enamel badge: a raised gold rim around a face of enamel in the color, one glossy
        highlight, a white emblem; a flat gold ring below 32 px."""
        R = radius(n)
        rim = max(1.0, round(n / 14)) if n <= 64 else n / 14
        d = emblem(d, n, shape)
        defs = linear(f"rdm{i}", 0, 0, 0, n, ((0, "#FFF1B8"), (0.5, "#D9A93A"), (1, "#9C7418")))
        face = (linear(f"rdh{i}", 0, n / 2 - R, 0, n / 2 + R,
                       ((0, tone(c, L=0.64, chroma=1.15)), (1, tone(c, L=0.46, chroma=1.15)))) if n >= 32 else "")
        defs += face
        inner = circle(n, R, f"url(#rdm{i})" if n >= 32 else "#C99A2E")
        inner += circle(n, R - rim, f"url(#rdh{i})" if n >= 32 else tone(c, L=0.54, chroma=1.15))
        de, be = paint_mono(d, n, i, "#FFFFFF", shadow=(tone(c, L=0.22), 0.5))
        inner += be
        if n >= 32:
            gd, gb = gloss(n, i, R - rim, 0.40)
            defs += gd
            inner += gb
        return framed(n, i, shape, defs + de, inner, "#6B4F12", "#FFE9A6", "#FFFFFF", "#FFF1B8")

    # ── button ────────────────────────────────────────────────────────────

    def style_button(n, c, d, i, shape="folder"):
        """Push button: a bevelled ring lit from the top left around a slightly hollow face, both
        in the color, a white emblem pressed into it."""
        R = radius(n)
        d = emblem(d, n, shape)
        dish = R * 0.80
        c0 = n / 2
        defs = (linear(f"rdb{i}", c0 - R, c0 - R, c0 + R, c0 + R,
                       ((0, tone(c, L=0.74, chroma=1.1)), (1, tone(c, L=0.38, chroma=1.1))))
                + linear(f"rdd{i}", c0 - dish, c0 - dish, c0 + dish, c0 + dish,
                         ((0, tone(c, L=0.50, chroma=1.15)), (1, tone(c, L=0.62, chroma=1.15)))))
        inner = circle(n, R, f"url(#rdb{i})" if n >= 24 else tone(c, L=0.46, chroma=1.1))
        inner += circle(n, dish, f"url(#rdd{i})" if n >= 24 else tone(c, L=0.58, chroma=1.1))
        if n >= 32:
            inner += circle(n, dish, "none", f' stroke="{tone(c, L=0.32)}" stroke-opacity="0.5" stroke-width="{num(max(1.0, n / 64))}"')
        de, be = paint_mono(d, n, i, "#FFFFFF", shadow=(tone(c, L=0.25), 0.45))
        return framed(n, i, shape, defs + de, inner + be, tone(c, L=0.26, chroma=0.9),
                      tone(c, L=0.80, chroma=0.8), "#FFFFFF", tone(c, L=0.80, chroma=1.3))

    # ── coin and its variants ─────────────────────────────────────────────
    # A struck coin: a metal rim, a reeded edge from 48 px, a face, a beaded inner ring from 64 px.
    # Each variant chooses its metal (a function of lightness) and how the emblem is struck.

    def gold(L):
        return tone("#C9A13B", L=L, chroma=0.95)

    def silver(L):
        return tone("#9AA3AE", L=L, chroma=0.35)

    def gunmetal(L):
        return tone("#4A5260", L=0.16 + L * 0.42, chroma=0.55)

    def relief(d, n, i, main, low, high):
        """The emblem struck in relief: lit above (high), shaded below (low)."""
        o = max(1.0, n / 72)
        ds, bs = paint_mono(d, n, f"{i}s", low)
        dh, bh = paint_mono(d, n, f"{i}h", high)
        dm, bm = paint_mono(d, n, i, main)
        return ds + dh + dm, (f'<g transform="translate({num(o * 0.6)} {num(o)})" opacity="0.8">{bs}</g>'
                              f'<g transform="translate({num(-o * 0.4)} {num(-o * 0.6)})" opacity="0.8">{bh}</g>' + bm)

    def lifted(n, i, defs, body, shadow):
        """The emblem lifted off the face by a drop shadow from 32 px: shadow = (offset and blur
        as shares of the icon size, opacity)."""
        if n < 32:
            return defs, body
        k, opacity = shadow
        fs, body = filtered(f"rdl{i}x", body, f'<feDropShadow dx="0" dy="{num(n * k)}" stdDeviation="{num(n * k)}" '
                                              f'flood-color="#000000" flood-opacity="{opacity}"/>', "150%")
        return defs + fs, body

    def picture(n, i, uri, size, ink=None):
        """A picture (logo, illustration, 3D render) centered on the face, recolored to one ink
        when given."""
        x = n / 2 - size / 2
        body = f'<image href="{uri}" x="{num(x)}" y="{num(x)}" width="{num(size)}" height="{num(size)}"/>'
        prims = ""
        if ink:
            r, g, b = (int(ink[k:k + 2], 16) / 255 for k in (1, 3, 5))
            prims += (f'<feColorMatrix type="matrix" values="0 0 0 0 {num(r)}  0 0 0 0 {num(g)}  0 0 0 0 {num(b)}  0 0 0 1 0" '
                      f'result="m"/>')
        if not prims:
            return "", body
        return filtered(f"rdp{i}", body, prims, "140%")

    # a long, soft shadow under every coin's emblem, logo or render (the user asked for it)
    LIFT = (0.030, 0.55)

    def coin(metal, strike, led=None):
        """A coin style: metal(L) gives its metal at a lightness; strike(n, c, d, i, metal) returns
        the emblem's (defs, body), d already placed on the face."""
        def style(n, c, d, i, shape="folder"):
            m = metal
            R = radius(n)
            rim = max(1.0, round(n / 12)) if n <= 64 else n / 12
            d = emblem(d, n, shape, COIN_EMBLEM)
            defs = (linear(f"rdc{i}m", 0, 0, n, n, ((0, m(0.86)), (0.5, m(0.66)), (1, m(0.50))))
                    + linear(f"rdc{i}f", 0, n, n, 0, ((0, m(0.66)), (1, m(0.84)))))
            inner = circle(n, R, f"url(#rdc{i}m)" if n >= 24 else m(0.62))
            if n >= 48:
                dash = 2 * math.pi * (R - rim / 2) / round(n * 0.9)
                inner += circle(n, R - rim / 2, "none", f' stroke="{m(0.40)}" stroke-opacity="0.55" stroke-width="{num(rim)}" '
                                                         f'stroke-dasharray="{num(dash * 0.4)} {num(dash * 0.6)}"')
            inner += circle(n, R - rim, f"url(#rdc{i}f)" if n >= 24 else m(0.76))
            if n >= 64:
                inner += circle(n, R - rim * 1.9, "none", f' stroke="{m(0.50)}" stroke-width="{num(n / 96)}" '
                                                           f'stroke-dasharray="{num(n / 96)} {num(n / 64)}" stroke-linecap="round"')
            de, be = lifted(n, i, *strike(n, c, d, i, m), LIFT)
            light = led or tone(c, L=0.72, chroma=1.3)
            return framed(n, i, shape, defs + de, inner + be, m(0.30), m(0.92), light, light)
        return style

    def by_color(c):
        return lambda L: tone(c, L=L, chroma=0.40)

    def per_icon(metal_of):
        """Coin styles whose metal depends on the icon's color: metal_of(c) -> metal(L)."""
        def make_style(strike):
            def style(n, c, d, i, shape="folder"):
                return coin(metal_of(c), strike)(n, c, d, i, shape)
            return style
        return make_style

    def struck(n, c, d, i, m):
        """The emblem struck in the coin's own metal."""
        if n >= 32 and not d["pixel"]:
            return relief(d, n, i, m(0.46), m(0.26), "#FFFFFF")
        return paint_mono(d, n, i, m(0.36))

    LOGO = 0.50                 # a logo's or picture's side on a coin, as a share of the cell

    def inked(style, ink="#000000"):
        """The style's logo (imports.<style>.art) in one ink, else the emblem flat in that ink."""
        def strike(n, c, d, i, m):
            art = art_path(style, d.get("icon", ""))
            if art:
                return picture(n, i, art_uri(art[1]), n * LOGO, ink)
            return paint_mono(d, n, i, ink)
        return strike

    def colored(n, c, d, i, m):
        """captivacolor's illustration or logo in its own colors, else the struck emblem."""
        art = art_path("captivacolor", d.get("icon", ""))
        if art:
            return picture(n, i, art_uri(art[1]), n * (0.54 if art[0] == "fluent" else LOGO))
        return struck(n, c, d, i, m)

    def rendered(n, c, d, i, m):
        """The emblem's Blender render in white plastic, its details cut through so that the coin
        shows in them (emblem_3d.py render coin3d); emblems drawn with strokes, which Blender
        cannot extrude, in the same white, shaded from pure white at the top to a light grey."""
        uri = view_render("coin", d.get("icon", ""), c)
        if uri is not None and n >= 32:   # below, a reduced render loses its holes: the white pattern
            return picture(n, i, uri, n * COIN_EMBLEM * 1.08 / RENDER_FILL)
        if n < 32:
            return paint_mono(d, n, i, "#FFFFFF")
        x0, y0, x1, y1 = pixel_box(d)
        grad = linear(f"rdw{i}", 0, y0, 0, y1, ((0.45, "#FFFFFF"), (1, "#D9D9DC")))
        de, be = paint_mono(d, n, i, f"url(#rdw{i})")
        return grad + de, be

    def enamelled(n, c, d, i, m):
        """The emblem filled with enamel of the icon's color, held by a raised line of the metal."""
        de, be = paint_mono(d, n, i, tone(c, L=0.56, chroma=1.2))
        if n < 32:
            return de, be
        grow = max(0.75, n / 72)
        fd, be = filtered(f"rde{i}", be, f'<feMorphology in="SourceAlpha" operator="dilate" radius="{num(grow)}" result="g"/>'
                                         f'<feFlood flood-color="{m(0.36)}"/><feComposite in2="g" operator="in" result="e"/>'
                                         f'<feMerge><feMergeNode in="e"/><feMergeNode in="SourceGraphic"/></feMerge>', "130%")
        return de + fd, be

    def night(n, c, d, i, m):
        """On dark gunmetal: the emblem struck in a bright tone of the icon's color."""
        if n >= 32 and not d["pixel"]:
            return relief(d, n, i, tone(c, L=0.72, chroma=1.2), "#000000", tone(c, L=0.90, chroma=0.6))
        return paint_mono(d, n, i, tone(c, L=0.74, chroma=1.2))

    tinted = per_icon(by_color)
    style_coin = tinted(struck)

    # ── orb ───────────────────────────────────────────────────────────────

    def style_orb(n, c, d, i, shape="folder"):
        """Glossy orb: a sphere of the color lit from the top left, a glow of light coming back
        at its bottom, a large white gloss over the top drawn above the white emblem."""
        R = radius(n)
        d = emblem(d, n, shape)
        c0 = n / 2
        defs = radial(f"rdo{i}", c0 - R * 0.25, c0 - R * 0.35, R * 1.45,
                      ((0, tone(c, L=0.80, chroma=1.2), None), (0.6, tone(c, L=0.54, chroma=1.3), None),
                       (1, tone(c, L=0.34, chroma=1.2), None)))
        inner = circle(n, R, f"url(#rdo{i})" if n >= 24 else tone(c, L=0.56, chroma=1.3))
        if n >= 32:
            defs += radial(f"rdb{i}", c0, c0 + R * 0.95, R * 0.9,
                           ((0, tone(c, L=0.85, chroma=1.2), 0.75), (1, tone(c, L=0.85, chroma=1.2), 0)))
            inner += f'<rect width="{n}" height="{n}" fill="url(#rdb{i})"/>'
        de, be = paint_mono(d, n, i, "#FFFFFF", shadow=(tone(c, L=0.22), 0.55))
        inner += be
        if n >= 32:
            gd, gb = gloss(n, i, R, 0.80)
            defs += gd
            inner += gb
        return framed(n, i, shape, defs + de, inner, tone(c, L=0.28, chroma=1.0), tone(c, L=0.88, chroma=0.6),
                      "#FFFFFF", tone(c, L=0.85, chroma=1.3))

    return {
        "badge": ("round enamel badge: raised gold rim, enamel face in the color, white emblem", style_badge),
        "button": ("round push button: bevelled ring lit from the top left, hollow face, white emblem", style_button),
        "coin": ("struck coin of metal tinted with the color, reeded edge, emblem in relief", style_coin),
        "coinink": ("silver coin, brand logos and emblems printed in pure black (captivaink's logos)",
                    coin(silver, inked("captivaink"))),
        "coincolor": ("coin tinted with the color, captivacolor's illustrations and logos in their colors",
                      tinted(colored)),
        "coin3d": ("coin tinted with the color, captiva3d's Blender renders on its face", tinted(rendered)),
        "coinaccent": ("coin of metal tinted with the Windows accent color, emblem in relief",
                       per_icon(lambda c: by_color(tone(windows_accent(c), chroma=1.6)))(struck)),
        "coingold": ("gold coin for every icon, emblem struck in relief", coin(gold, struck)),
        "coinenamel": ("silver coin, the emblem filled with enamel of the color inside a raised line",
                       coin(silver, enamelled)),
        "coinnight": ("dark gunmetal coin, the emblem struck in a bright tone of the color", coin(gunmetal, night)),
        "orb": ("glossy orb of the color, light coming back at its bottom, large gloss, white emblem", style_orb),
    }
