# Styles, colors, inspirations

## Contents
1. Available styles
2. Category colors
3. Adding a style
4. Inspirations
5. Free pictograms for emblems
6. Trends 2024-2026

## 1. Available styles

Preview of seventeen of the styles on the example icon, the "Text" file: `assets/previews/styles-text.png`.
For a given icon: `python <skill>/scripts/folder_icons.py <Name> --compare`. No style draws a
folder shape any more: an icon for a folder is drawn as a tile (`icon_svg`), and the preview shows
the file. The first rows of the table were written for the folder: read their "folder" as the shape
that carries the emblem (tile, file or drive), its "back" as the band left visible at the top of
that shape and its "front" as the face.

| Style | What defines it | Small sizes | Light / dark |
|---|---|---|---|
| `tinted` | Folder fully tinted (subtle gradient), white paper, light top line; **white knocked-out** emblem | Very good: color + white silhouette | Good with a medium hue |
| `engraved` | Tinted folder in slight relief, top highlight, no paper; **engraved** tone-on-tone emblem (darker, light edge below from 32 px) | Good; the emblem has less contrast | Good: the folder carries its own contrast |
| `flat` | Flat fills, no gradient or effect: dark back, medium front; darker emblem | Very good, very sharp | Good |
| `glass` | Saturated mid-tone back, paper, **frosted glass front** (real blur of what is below, light veil, edge line); white emblem with shadow | Plain front without blur below 32 px | Best on light or beige wallpapers, fair on dark; the effect is simulated inside the icon (an .ico cannot blur the background) |
| `outline` | Colored stroke fitted to the pixels (1 px up to 32, 2 px from 40 to 64, 3 px at 96, 8 px at 256), very light fills; emblem filled with the color | Good; the emblem is tight at 16 px | Good thanks to the light fill |
| `neon` | Charcoal folder, glowing outline and halo (from 48 px); light glowing emblem | Good | Excellent on dark, diffuse halo on light: for a "games" series, not for everything |
| `obsidian` | Charcoal back, near-black glossy front with a light top edge; **luminous emblem** in the color (diagonal gradient, light at the top left) on a soft round glow (from 24 px) with a dark drop shadow (from 48 px); same folder for the whole series. Its own folder shape (taller front from y = 52 of 256, radii 30, long rounded tab), measured on a reference application icon | Very good: bright emblem on black | Excellent on light and beige wallpapers; on a dark background the folder melts into it and only the gray top and the emblem show (as rustyfiles) |
| `fluent` | Windows 11 yellow folder; colored gradient emblem, white details; the color only affects the emblem | Good | Yellow fails 3:1 on white, like the Windows folder |
| `sticker` | Die-cut sticker: flat bold fills, white emblem, a **white rim** along the whole silhouette (its outer pixels, 1 px up to 32, 8 px at 256), a soft lift shadow from 48 px | Very good: the rim draws the outline | Excellent on dark (the rim detaches it), weak on beige (white rim, mid body) |
| `vivid` | The face sweeps across **two neighboring hues** (diagonal gradient, lighter at the top left), deeper back, white emblem; after Microsoft 365 (2025) | Good | Good on white and dark, fair on beige |
| `retro` | **Pixel art** after Windows 95: drawn at 16, 20 or 24 px with whole pixels, dark outline, bevel (light top left, dark bottom right), emblem in the outline color with white details; enlarged by a whole factor above 24 px (`RETRO_BASE`: 32 = 16 × 2, 96 = 24 × 4, 256 = 24 × 10) | Excellent: it is drawn for them | The most even on the three backgrounds (the dark outline holds on light ones) |
| `brutalist` | Neo-brutalism: **thick black outline**, flat bright fills, white paper, black emblem, a hard shadow offset to the bottom right from 32 px (no blur) | Very good | Even on the three backgrounds; the black outline vanishes on dark, the bright fill stays |
| `duotone` | One hue at two strengths: **pale body**, emblem in the full color; after Phosphor's duotone | Good on dark | Excellent on dark; the pale body vanishes on white and beige (only the emblem stays) |
| `clear` | **Clear glass** after Liquid Glass's clear look: an almost transparent body (the background shows through), bright white rim, reflection at the top left, emblem in the color | Weak: thin rim | Good on dark; on white and beige only the emblem and the rim show |
| `aqua` | Glossy candy of the 2000s: saturated vertical gradient, **large white gloss** over the top half of the face (from 24 px), light line at the bottom, white emblem | Good | Good on dark, fair on white and beige |
| `clay` | **Soft 3D**: matte rounded volumes, inner light at the top left and shade at the bottom right, contact shadow, puffy white emblem; flat below 40 px | Good (flat there) | Excellent on dark, good on white, weak on beige |
| `skeuo` | Modern skeuomorphism after macOS Big Sur: realistic gradients, paper in the folder, bright top edge, **embossed** emblem (darker, light edge below), soft shadow from 48 px | Good | Excellent on dark; light body, weak on beige |
| `papercut` | **Stacked paper**: two or three sheets of the color, each smaller and lighter, lifted by short soft shadows; the emblem cut through them (darker, light edge below); faint grain from 64 px (`styles_material.py`) | Good: two sheets, no shadow below 32 px | Even on the three backgrounds |
| `enamel` | **Enamel pin**: flat enamel held by raised gold lines (outline and emblem), the emblem's gold on a dark seat, one glossy highlight, a dark bronze edge outside the gold | Good: a flat gold line below 32 px | Excellent on dark; fair on beige thanks to the bronze edge |
| `chrome` | **Y2K chrome**: silver body with hard reflection bands and a sharp horizon, thin dark outline, a diagonal glint; the category color goes to the emblem | Good: the dark outline holds | Good on dark, fair on light |
| `holo` | **Holographic foil**: pastel rainbow (pink, cyan, lilac, yellow), a white shimmer band, a darker rim for the pale body, emblem in a mid-dark tone of the color | Good thanks to the rim | Even on the three backgrounds |
| `halftone` | **Risograph**: two inks (the color and a dark key), a dot screen shading the lower face from 32 px, the emblem in paper color with its dark ink printed off register | Good: no screen below 32 px | Very even |
| `lowpoly` | **Low-poly**: the face cut into flat triangles of slightly different lightness, lighter at the top left (2 to 3 facets at 16 px), thin seams from 64 px; white emblem | Good | Good on dark and white, fair on beige |
| `patch` | **Embroidered patch**: thick raised edge in a darker thread, twill texture from 32 px, dashed stitch line from 40 px, emblem in light satin thread | Good: a solid edge below 40 px | Excellent on white and beige |
| `captiva` | **The Captiva icon theme** (GPL-3.0): the theme's very tile (a superellipse 89 % of the icon wide in the theme, fitted to 95 % from 32 px as every tile, at the top, light edge, face darkening towards the bottom, soft shadow), recovered from its own pictures by `theme_tile.py` and recolored; apps take the color (chroma ×0.8, the theme's muted palette) and a white emblem modeled as the theme's (pure white down to its middle, 11 % darker at the bottom, a short soft shadow), folders, files and drives sit as a small colored shape on its light grey tile, with the same shadow. Icons mapped in `imports.captiva.icons` are the theme's own pictures (`theme_import.py`) | Good: a colored tile at 24 px and below, for every shape | Good on both: the lip and the shadow hold the light grey tile on beige |
| `captivacolor` | **captiva with illustrations**: the same tile and originals; icons mapped in `imports.captivacolor.art` get a detailed illustration instead of the white emblem (a Fluent UI Emoji object on a Fluent folder or page, a brand logo or an application's own icon on a light tile, a badge on a drawn drive); the others keep the white emblem | As `captiva`; the illustration alone on the tile at 24 px and below | As `captiva` |
| `captiva3d` | **captiva in 3D**: the same tile and originals; the emblem rendered by Blender (`emblem_3d.py`): the silhouette extruded in white plastic with a rounded bevel, the details as raised glossy inlays in a deep tone of the color; `emblem.json` may set `materials` (`plastic`, `accent`, `metal`, `glass`, `#RRGGBB`) per layer. Emblems drawn with strokes keep the flat white emblem | As `captiva` (the render reduced) | As `captiva` |
| `captivamono` | **captiva with monochrome brand logos**, as the theme draws GitHub's (`web-github`, measured): a white tile (the template shaded at 0.55), the logo in one flat dark grey #333333 over 78 % of the tile, the theme's short soft shadow. Logos mapped in `imports.captivamono.art` (`si:` Simple Icons, single color by design; `logo:` gilbarbara logos forced to one color); every other application gets its emblem in the same ink and size; files are a page as tall as a logo with its corner folded down (parted by a cut) and the emblem cut out large; folders and drives are a solid silhouette in the ink with the emblem cut out (as the cat in GitHub's disc); a shape listed in `imports.captivamono.bare` shows the emblem alone; no colored original | The logo alone, reduced | Good on both: white tile, dark logo |
| `captivaink` | **captiva with black brand logos**, as captivacolor draws its black logos (ChatGPT, Codex, Rust, Grok): the same logos as `captivamono`, in pure black over 64 % of a light grey tile (#E6E6E6, the template at full depth; from 32 px the tile is enlarged to fill the cell, as application icons do), the wider soft shadow of captiva; every other icon in pure black the same way as `captivamono`; a shape listed in `imports.captivaink.bare` (e.g. `["folder"]`) shows its emblem alone on the tile, as an application | The logo alone, reduced | Good on both |
| `captivanight` | **captivaink's negative**, for a dark File Explorer: the same logos and emblems (`imports.captivanight.like: captivaink`) in pure white over 64 % of an anthracite tile (#2E2E2E), under a long shadow nearly black so that it shows on the dark tile | The logo alone, reduced | Excellent on dark; the dark tile carries it on light backgrounds |
| `captivaduo` | **captivamono in color**: the white tile, each logo in one flat color, the icon's own (the brand's), darkened enough to hold on white, under a long dark shadow (`imports.captivaduo.like: captivamono`; folders as the emblem alone, `bare: ["folder"]`) | The logo alone, reduced | Good on dark; the white tile fades on white |
| `captivamononight` | **captivamono's negative**: the anthracite tile of captivanight (#2E2E2E), the logos and emblems of captivamono (`imports.captivamononight.like: captivamono`) in a light grey #EBEBEB at its size (78 % of the tile), under a darker shadow | The logo alone, reduced | Excellent on dark; the dark tile carries it on light backgrounds |
| `squircle` | **The Captiva theme's original look** (its 2014 preview, which differs from the theme's current pictures), measured on that preview (`styles_squircle.py`): every icon is a tile, a superellipse (exponent 5) 95 % of the cell wide (87 % in the preview) seen as a thin slab: a lighter band at the top and a darker lip at the bottom (a tenth of the tile each, following its curve), a soft shadow from 32 px. Apps take the icon's color as it is (vivid) and a flat white emblem with a short soft shadow; folders, files and drives are drawn at a smaller size of their own (`INNER_SIZE`: the 16 px folder in the 32 px tile, 24 in 48, 48 in 96) on the theme's near-white tile | Good: a colored tile at 24 px and below, for every shape; the inner shape stays on whole pixels | Excellent on dark; the near-white tiles of folders and files fade on white (the lip and the shadow outline them) |
| `coin` | **Struck coin** (`styles_round.py`): every icon is a disc touching the edges of the cell (a disc covers a fifth less than a square tile), metal tinted with the color (chroma ×0.40, lit from the top left), a rim with a reeded edge from 48 px and a beaded inner ring from 64 px, the emblem struck in relief (lit above, shaded below) over 44 % of the cell under a long soft shadow (3 % of the icon, 55 %). Folders and applications are the disc alone; a file keeps a mark of its sheet, the disc's top-right cut off along a fold and folded down in front of it; a drive keeps its light, a dot at the bottom right | Good: flat struck emblem and a 2 px light below 32 px | Fair on white and beige (pale metal), good on dark |
| `coin3d` | **coin with the 3D renders**: the emblem rendered by Blender in white plastic, its details left transparent so that the coin shows through them as through the flat emblems' cut-outs (`emblem_3d.py render coin3d` → `_source/blender/coin/`, a holdout material on the inlays: a boolean cut broke overlapping details); emblems drawn with strokes in the same white, shaded to a light grey at the bottom | The white pixel pattern at 24 px and below (a reduced render loses its holes) | As `coin` |
| `coinink` | **coin with black logos**: a silver coin, the brand logos and application icons of `captivaink` (`imports.captivaink.art`) and every other emblem printed in pure black, under the same shadow | The logo alone, reduced | Good on both: black on silver |
| `accent` (files and drives) | Since December 9, 2026 files and drives are drawn as applications on the accent tile (`marked_tile` in `styles_captiva.py`): a file has the tile's top-right corner cut off and folded down in front of it, the emblem a little smaller and moved down left; a drive has a small light at the bottom right (2 px below 32 px) | The fold and the light stay at 16 px | Depends on the accent |
| `liquidglass` | **Thick tinted glass**, as iOS 26 draws it (`styles_advanced.py`, drawn in SVG, not rendered): a rounded tile of the color partly transparent (50 % opaque at the top to 86 % at the bottom, the background shows through), light gathered at the bottom as in a lens, a sheen across the top from 48 px, a bright rim lit at the top left, the white emblem with cyan and magenta fringes from 48 px where the glass bends the light, a soft shadow. Files: the tile's top-right corner cut off and folded down; drives: a small light at the bottom right (2 px at 24 px and below), as in every advanced style | Opaque tile, white emblem | Good on both; the transparency takes the background's tone |
| `mica` | **Windows 11 acrylic**: a dark frosted tile tinted with the color (84 % opaque), a glow of the color at the top left, a fine grain (feTurbulence) from 48 px, a hairline of light along the top, the emblem in a bright tone of the color with a soft glow | Opaque tile | Excellent on dark; the dark tile holds on beige |
| `vitrail` | **Stained glass**: the tile cut into Voronoi pieces (14 from 64 px, 8 at 32-48, the same layout at every size of an icon) in shades and nearby hues of the color, the emblem in pale amber glass ringed with lead (the emblem's mask dilated), black lead joints and border, a grain from 64 px, light brighter at the center | Flat color tile, amber emblem, 1 px lead border | Excellent on both (the lead outlines it) |
| `dotmatrix` | **LED dot-matrix display**: a black panel with a grid of unlit dots, the emblem lit dot by dot (every dot whose center falls in the emblem: dot centers kept by the emblem's mask, then grown to round dots by a filter), in a bright tone of the color with a glow; pitch `DOT_PITCH` (10 px at 256, 3 at 48 and 64, 2 at 32 and 40) | The emblem's own pixel pattern, lit | Excellent on dark; small details vanish at 48 px |
| `origami` | **Folded paper**: a cream sheet folded once along its diagonal (two faces, a crease), the emblem folded in four facets of the color meeting at its center (lit from the top left), lifted by a soft shadow | Two tones split at the center | Good on dark and beige; the cream tile fades on white |
| `aurora` | **Northern lights**: a night tile crossed by soft veils of the color and two neighboring hues, a few stars, the emblem in glowing white | Night tile, white emblem | Excellent on both |
| `comic` | **Comic-book panel**: a thick black outline, a flat color, a dot-screen shadow at the bottom right, a pale yellow burst behind the emblem, the emblem in the color outlined in black | Flat tile, black outline | Excellent on both; busy at 48 px |
| `marble` | **Veined marble** tinted with the color (turbulence veins, fine grain), the emblem engraved into it and filled with gold | Pale tile, dark gold emblem | Good on dark; the pale tile stands out little on beige |
| `watercolor` | **Watercolor wash** on grained paper: a pool of the color with wandering edges, pigment gathered along them, the emblem left as white paper | A square of the color on paper | Good on both |
| `carbon` | **Woven carbon fiber**, a rim of the color, the emblem in brushed aluminium | Dark tile, rim of the color | Excellent on beige, good on dark (the rim outlines it) |
| `glitch` | **Cyberpunk glitch**: a near-black tile with scanlines, the emblem in a neon tone of the color split into cyan and magenta channels, a few horizontal slices shifted aside | Neon emblem, no split | Good on both; fine detail lost at 48 px |
| `synthwave` | **1980s synthwave**: a night sky over a perspective grid in the color, a striped setting sun behind the emblem, the emblem in chrome (sky above its middle, ground below) | Night tile, chrome emblem | Good on both; the emblem is small at 48 px |
| `sketch` | **Pencil sketch** on paper: the emblem's outline drawn twice with a slightly trembling line, hatched in pencil over a light wash of the color laid a little off | Paper tile, emblem in the color | Good on dark, fair on beige |
| `guilloche` | **Banknote**: tinted security paper with guilloche rosettes in the color, a double frame, the emblem engraved in line hatching inside a solid outline | Tinted tile, solid emblem | Good on both; busy at 48 px |
| `pcb` | **Printed circuit board**: solder mask in a deep tone of the color, a few traces ending in pads and vias, the emblem as a gold (ENIG) copper pour framed by a white silkscreen line, a green LED on drives | Mask tile, gold emblem | Excellent on both |
| `artdeco` | **Art deco lacquer** (`styles_graphic.py`): a tile in a night tone of the color with tighter corners (13 % of its side), a sunburst fanning out from its base (16 rays, gold hairlines between them from 64 px), a gold frame doubled by a hairline from 48 px, a gold lozenge in the middle of each side from 64 px, the emblem in bevelled gold on a dark seat | Night tile, flat gold emblem, 1 px gold border | Good on beige and dark: the gold frame outlines it |
| `graffiti` | **Stencil on a brick wall**: a dark wall (courses of bricks from 48 px, stains, grain), the emblem sprayed in a bright paint of the color over a white first coat set a little off, a speckled mist of overspray around it, two to four runs of paint below it (the emblem's alpha swept downwards and kept in thin columns), slightly ragged edges | Dark tile, emblem in the paint color | Good on beige and dark; the runs blur the emblem's lower edge at 32 to 48 px |
| `longshadow` | **Flat design with a long shadow**: a flat tile of the color, the white emblem casting a shadow at 45° down to the tile's edge (the emblem's alpha swept along the diagonal by doubling offsets), fading with distance from 32 px | The same on whole pixels (the shadow moves by 1 px steps) | Good on beige and dark |
| `linocut` | **Linocut print**: cream paper, a block inked in the color inside a paper margin, the emblem printed in black inside a halo carved out around it, gouge marks radiating from the halo, a carved line inside the emblem's top-left edge, ragged edges, specks where the ink did not take from 48 px | Tile of the color, black emblem ringed by 1 px of paper | Good on beige and dark: black, paper and color hold everywhere |
| `ukiyo` | **Japanese woodblock print**: cream paper, a sky graded in the color from the top, a vermilion sun behind the emblem, rows of overlapping waves in a deep tone of the color across the bottom, the emblem in dark ink ringed with paper, from 64 px a small red seal at the top left and a paper grain | Paper tile, ink emblem, a band of the color at the bottom, the seal as a red square (the sun would dim the emblem) | Good on beige and dark |
| `stamp` | **Postage stamp**: cream paper with perforated edges (11 holes a side, 7 below 64 px; nearly square corners), a panel printed in the color with fine engraved lines from 64 px and a paper hairline frame, the emblem left in paper on a seat of the color, from 64 px a postmark (two rings, four wavy lines) across the top left | Paper tile, panel of the color, paper emblem, no perforation | Good on beige and dark; the only style whose outline is not the rounded tile |
| `clapper` | **Clapperboard** (`styles_objects.py`): a nearly square black tile (corners 7 % of its side), its top quarter a hinged bar with slanted stripes in black and in a gradient across three neighboring hues of the color (hue −40° light to hue +40° deep), a sheen on the bar, a dark hinge line, screws at the left from 48 px, the emblem in white chalk on the slate below, a grey rim | Black tile, bar of 3 to 5 px with stripes drawn as pixel steps, chalk emblem moved down 1 or 2 px | Good on beige; 81 % of the icon at 3:1 on a light background, 21 % on a dark one, where the stripes and the white emblem carry it |
| `coinaccent` | **coin in the Windows accent color** (chroma ×1.6 of the accent): rebuilt with `accent` by `accent_sync.py` when the accent changes, not by a series build | As `coin` | Depends on the accent |

**Hue sweeps** (`styles_hues.py`): twelve styles draw the color across three neighboring hues
instead of one, so a red icon runs from pink to orange: `linocut` (a rainbow roll, diagonal, ±55°),
`guilloche` (iris printing, left to right, ±70°), `watercolor` (wet-in-wet, diagonal, ±40°),
`graffiti` (a spray fade, top down, ±45°), `lowpoly` (diagonal, ±40°), `longshadow` (flat 2.0,
diagonal, ±35°), `neon` (left to right, ±50°), `dotmatrix` (left to right, ±50°), `ukiyo` (bokashi,
top down, ±55°), `mica` (diagonal, ±40°), `artdeco` (a dusk, bottom up, ±55°) and `obsidian`
(diagonal, ±40°). The style is drawn three times, in the color turned −spread, 0 and +spread degrees
of OKLCH hue (a little lighter at the start, deeper at the end), each drawing kept through a linear
mask along the direction; the masks add up to one and the drawings are summed (`mix-blend-mode:
plus-lighter` in an isolated group). Whatever the style paints in the color sweeps across the hues;
black, white, paper and gold stay as they were, and the pixels of the small sizes do not move. The
sum needs the browser renderer; the SVG is three times as large and renders about three times as
slowly. To sweep another style, add it to `SWEEPS` (direction, spread, lift).

Also registered: six styles of `folder_icons.py` proposed for a light warm wallpaper and the dark
Explorer, which a series build does not produce unless they are listed in its `styles` (`ink`: one near-black
shape for the whole series, the emblem knocked out in cream, the category color as a rule above it;
`ruled`: cream paper outlined in dark ink, the color as a band across the face, ink emblem;
`imprint`: a rubber stamp, the emblem printed in the color on cream paper with a lighter second
pass shifted down and right; `inlay`: charcoal stone, the emblem in the color inside a light rim;
`foil`: a near-black plate over the color, the emblem cut out of the plate; `slab`: the color held
dark, its right side cut away as the slab's thickness), the craft styles of
`styles_craft.py` (`ceramic`, `terminal`, `terminalamber`, `wood`, `leather`, `blueprint`; `glyphonly`,
the emblem alone without a tile, its small sizes drawn from a larger size's drawing, `DRAWING_SIZE`;
`isometric`, a Blender object standing on a plinth in three-quarter view, `emblem_3d.py render
isometric`), `neumorph` and `neumorphnight` (soft UI: the tile in the background's own color, raised by two soft
shadows, for a light desktop and a dark File Explorer; `styles_advanced.py`), the other round styles (`badge`, `button`, `orb`) and the other coins (`coincolor`,
`coingold`, `coinenamel`, `coinnight`).

Share of the icon at 3:1 contrast, measured on a violet folder icon at 16 / 48 / 256 px (Microsoft
rule: at least 50 % on light and on dark backgrounds). The beige column is a light desktop
wallpaper (#E2C4B0), darker than white: light colors cannot contrast with it.

| Style | White | Beige wallpaper | Dark (#191919) |
|---|---|---|---|
| `tinted` | 72 / 68 / 71 % | 21 / 11 / 12 % | 84 / 92 / 91 % |
| `engraved` | 76 / 73 / 74 % | 47 / 38 / 37 % | 78 / 84 / 84 % |
| `flat` | 99 / 100 / 100 % | 41 / 38 / 36 % | 58 / 62 / 64 % |
| `glass` | 73 / 59 / 61 % | 71 / 51 / 58 % | 49 / 51 / 44 % |
| `outline` | 51 / 38 / 32 % | 50 / 36 / 32 % | 49 / 64 / 68 % |
| `neon` | 79 / 83 / 83 % | 48 / 60 / 66 % | 51 / 40 / 33 % |
| `obsidian` | 89 / 92 / 92 % | 80 / 84 / 85 % | 19 / 16 / 16 % |
| `fluent` | 19 / 2 / 10 % | 2 / 0 / 4 % | 100 / 100 / 99 % |
| `sticker` | 52 / 64 / 69 % | 10 / 13 / 15 % | 90 / 86 / 85 % |
| `vivid` | 73 / 68 / 73 % | 39 / 40 / 42 % | 79 / 84 / 82 % |
| `retro` | 64 / 53 / 53 % | 64 / 53 / 53 % | 36 / 47 / 47 % |
| `brutalist` | 53 / 41 / 40 % | 52 / 40 / 40 % | 48 / 60 / 60 % |
| `duotone` | 19 / 16 / 15 % | 0 / 0 / 0 % | 100 / 100 / 100 % |
| `clear` | 26 / 22 / 22 % | 0 / 0 / 0 % | 69 / 80 / 78 % |
| `aqua` | 58 / 45 / 47 % | 35 / 34 / 37 % | 70 / 76 / 73 % |
| `clay` | 65 / 62 / 63 % | 0 / 1 / 1 % | 98 / 99 / 99 % |
| `skeuo` | 40 / 27 / 27 % | 19 / 15 / 15 % | 80 / 85 / 84 % |
| `papercut` | 99 / 65 / 66 % | 41 / 43 / 52 % | 57 / 61 / 60 % |
| `enamel` | 56 / 55 / 60 % | 22 / 22 / 22 % | 79 / 78 / 78 % |
| `chrome` | 51 / 28 / 31 % | 37 / 23 / 21 % | 66 / 78 / 82 % |
| `holo` | 52 / 38 / 32 % | 50 / 37 / 32 % | 48 / 64 / 69 % |
| `halftone` | 81 / 83 / 84 % | 45 / 42 / 40 % | 55 / 59 / 63 % |
| `lowpoly` | 80 / 73 / 73 % | 30 / 23 / 34 % | 77 / 79 / 79 % |
| `patch` | 81 / 77 / 82 % | 80 / 62 / 64 % | 55 / 51 / 53 % |
| `captiva` | 73 / 37 / 41 % | 6 / 10 / 11 % | 88 / 89 / 88 % |
| `squircle` | 77 / 24 / 23 % | 4 / 6 / 7 % | 95 / 93 / 93 % |

`captiva` folders sit on the theme's light grey tile, close to the beige: its shadow and its lip
outline it, but few pixels reach 3:1. Its application tiles take the color and hold better.

The captiva family reads the Captiva theme (GPL-3.0) from `<icons folder>/_source/third-party/captiva-icon-theme/`
(theme pictures, `imports.captiva.icons`) and its recovered tile from `_source/third-party/captiva-tile/`
(`theme_tile.py build captiva`). Without them the styles still work: a drawn approximation of the tile
stands in and no original picture is used. To get the theme, ask the user, then download the
repository archive (`https://github.com/captiva-project/captiva-icon-theme/archive/refs/heads/master.zip`)
and extract its `Captiva/` folder there; icons shared outside the PC stay GPL-3.0 and credit the theme.

No style wins everywhere: a body light enough for dark backgrounds washes out on light ones, and
the reverse. `glass` keeps its body at mid lightness (OKLCH 0.40-0.50) to hold on all three and
softens its edge line below 64 px; `retro` and `brutalist` hold on all three thanks to a dark
outline. Check on the user's real backgrounds (wallpaper, Explorer theme).

**Pixel art (`retro`).** `icon_svg` draws a style listed in `PIXEL_BASE` at its base size (16, 20 or
24 px, where the emblems have their pixel patterns) and enlarges it by a whole factor, with
`shape-rendering="crispEdges"`: every pixel of the base becomes a square block. The style itself
draws only whole-pixel rectangles (`_retro_masks` tests the pixel centers against the shape).

The styles set the lightness of each part themselves (in OKLCH): the icon color mostly provides
the hue and saturation. A very light or very dark color is brought back to the style's
lightness; a yellow becomes mustard in `tinted`, which keeps it legible on light backgrounds.

**Shapes.** Every style draws a `tile` (a folder, an application, a shortcut or a system object:
a rounded square spanning 95 % of the cell), a `file` (an upright sheet as high as the tile,
top-right corner folded) and a `drive` (a flat box as wide as the tile, about 62 % of the cell
high, a small light at its bottom right). One tile size serves every style: `engine.tile_margin`
gives the margin in whole pixels (1 px from 16 to 48 px, 2 px at 64 and 96, 6 px at 256), which
`TILE_GEOMETRY`, `FILE_GEOMETRY`, the drive's sides, the `box()` of the advanced, graphic and
object modules, squircle's `GEOMETRY` and captiva's fitted pictures (its imported icons too, from
32 px) all follow; a tile's soft shadow stays inside that margin (`engine.tile_shadow`), and the
coins are discs of the same width. The
folder shape is still in the code (`folder_layers`, `GEOMETRY`), but `icon_svg` turns the shape
"folder" into "tile" before any style draws. The styles of `folder_icons.py` and
`styles_material.py` give these shapes their materials: the back, of
which a band stays visible at the top (it is what shows on a dark background in `obsidian`),
the front as the face, highlight, outline, glass; the folded corner is a
lighter back, the light takes the emblem's color (with a halo in `obsidian` and `neon`). Set with
`--shape`, kept in `series.json`. Geometry: `TILE_GEOMETRY`, `FILE_GEOMETRY`, `DRIVE_GEOMETRY` in
`scripts/folder_icons.py`; drawing: `shape_layers()`.

## 2. Category colors

One color per category, different enough to tell apart at a glance. Suggestions:

| Category | Color | | Category | Color |
|---|---|---|---|---|
| Games | `#7B61FF` violet | | Projects, code | `#30A46C` green |
| Music | `#E5484D` red | | Downloads | `#12A594` teal |
| Videos | `#F76B15` orange | | Archives | `#AD7F58` brown |
| Pictures, photos | `#0090FF` sky blue | | Software | `#00A2C7` cyan |
| Documents | `#3E63DD` blue | | Personal | `#D6409F` pink |

Do not rely on color alone to convey meaning: the emblem must be enough (color blindness, grayscale).

## 3. Adding a style

The quickest way is a declarative theme (`theme.json`, no code), made from scratch or measured on
an image or a folder of icons: `references/themes.md`. A style that needs drawing code lives in
`scripts/folder_icons.py` or in a module of its own (`styles_material.py`, `styles_captiva.py`,
`styles_squircle.py`, `styles_craft.py`, `styles_round.py`, `styles_advanced.py`, `styles_graphic.py`,
`styles_objects.py`; `styles_hues.py` sweeps existing styles across three hues):
1. Write `style_<name>(n, color, drawing, ident, shape="folder") -> (defs, body)`. In a module of
   its own, put it inside `make(ns)`, which takes the helpers below from `ns` (folder_icons'
   namespace: the module imports nothing from folder_icons, so there is no circular import) and
   returns `{name: (description, function)}`.
   - `carrier(shape, n, ident, drawing, back=…, front=…, paper=…, highlight=…, shade=…, stroke=…,
     stroke_glow=…, glass=…, light=(color, halo))` draws the folder, or the tile, file or drive,
     and returns `(defs, body, drawing)`: paint the returned drawing, moved onto the face. Each
     color is plain or a (top, bottom) pair for a gradient; `light` is the drive's light.
   - `paint_mono(drawing, n, ident, color, shadow=…, glow=…)`: single-color emblem, knocked-out details.
   - `paint_color(drawing, n, ident, top, bottom, detail, shadow=…)`: gradient emblem, details laid on top.
   - `tone(color, L=…, dL=…, chroma=…)` and `mix(a, b, t)` (in `engine.py`) compute the shades.
2. Register it in `STYLES` with a one-line description; a module of its own is registered at the
   end of the `STYLES` block of `folder_icons.py` with `import styles_<x>` and
   `STYLES.update(styles_<x>.make(globals()))`. A style that draws folders, files and drives at a
   smaller size on its own tile declares it in `INNER_SIZE` (`{size: (inner size, scale)}`):
   `icon_svg` then passes it that size's drawing as `drawing["inner"]` (see `styles_squircle.py`).
3. Keep the shared emblem zones (`ZONE`): the emblems' pixel patterns depend on them. A style
   may give the folder its own shape with `carrier(…, geo=…, front_radius=…, tab_corner=…)`
   (passed on to `folder_layers`; see `OBSIDIAN_GEOMETRY`), as long as the front panel still
   holds the zones.
4. Rules: no shadow or blur when `drawing["pixel"]` is true (16-24 px); light from the top
   left; check `--compare` at every size, with a folder and with the example file (`Text`), and
   `ico_tool.py verify` (contrast).

## 4. Inspirations

Overview gathered by web research; the themes' images were not viewed (style described from
their SVGs or documentation) and legibility at 16 px is deduced from the guides.
✔ = available style, or close to one.

| Style | Traits | 16 px | References (license) |
|---|---|---|---|
| ✔ Tinted flat + white glyph | Folder in one color per category, solid white glyph | Good | [Tela](https://github.com/vinceliuice/Tela-icon-theme) (GPL-3.0) · [Fluent icon theme](https://github.com/vinceliuice/Fluent-icon-theme) (GPL-3.0) · [Folcolor](https://github.com/kweatherman/Folcolor) (MIT, recolors the Windows folder) |
| ✔ Engraved tone-on-tone | One hue, darker or recessed emblem, slight relief, top highlight | Medium | [Papirus](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme) (GPL-3.0, one SVG per size from 16 to 128) · [Colloid](https://github.com/vinceliuice/Colloid-icon-theme) (GPL-3.0) · [Yaru](https://github.com/ubuntu/yaru) (CC BY-SA 4.0) · embossed symbols of macOS Tahoe ([AppleInsider](https://appleinsider.com/inside/macos-tahoe/tips/how-folder-emoji-customization-works-in-macos-tahoe)) |
| ✔ Fluent color | Rounded shapes, soft 120° gradients, light from the top left, front view | Good when simplified | [Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons) (MIT) · [Microsoft 365, 2025](https://microsoft.design/articles/fluid-forms-vibrant-colors/) (visual model only; trademarks) |
| ✔ Soft 3D ("clay") | Rendered volumes, matte material, contact shadow | Poor: provide a flat version at 16-32 | [Fluent Emoji](https://github.com/microsoft/fluentui-emoji) (MIT) · [3dicons](https://github.com/realvjy/3Dicons) (CC0) |
| ✔ Glass (Liquid Glass, acrylic) | Translucent layers, highlights, blur | Poor: opaque core and edge line | [Liquid Glass](https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/) · [Acrylic](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic) · [NN/g](https://www.nngroup.com/articles/glassmorphism/) |
| ✔ Duotone | One glyph, two opacities of one hue (20 % and 100 %) | Good if the light layer is large | [Phosphor](https://github.com/phosphor-icons/core) (MIT) |
| ✔ Outline | Constant stroke, round caps | Good if fitted to the pixels (GNOME: never 1 px at 16) | [Lucide](https://github.com/lucide-icons/lucide) (ISC) · [Tabler](https://github.com/tabler/tabler-icons) (MIT) · [GNOME HIG](https://developer.gnome.org/hig/guidelines/ui-icons.html) |
| ✔ Neon / gradient | Saturated gradients, vivid outlines | Medium | [Candy icons](https://github.com/EliverLara/candy-icons) (GPL-3.0) · [Sweet-folders](https://github.com/EliverLara/Sweet-folders) (GPL-3.0) |
| ✔ Modern skeuomorphism | Squircle, realistic materials, soft shadow | Weak without a drawing per size | [WhiteSur](https://github.com/vinceliuice/WhiteSur-icon-theme) (GPL-3.0) |
| Isometric | 30° projection, three faces | Poor (staircases); Microsoft advises against it | [isometric-icons](https://github.com/richbl/isometric-icons) (MIT) |
| ✔ Retro pixel art | Whole pixels, reduced palette, dark outline | Excellent if drawn natively at 16 and 32 | [Chicago95](https://github.com/grassmunk/Chicago95) (GPL-3.0+/MIT) · [pixelarticons](https://github.com/halfmage/pixelarticons) (MIT) |
| Neumorphism | Light and dark double shadow, background color | Very poor; insufficient contrast | [Axess Lab](https://axesslab.com/neumorphism/) — avoid |

Themes under GPL or CC BY-SA serve as inspiration: do not copy their files into a series without
respecting their license. Windows folder packs found without a stated license (e.g.
[sameerasw/folder-icons](https://github.com/sameerasw/folder-icons)) cannot be reused as they are.

## 5. Free pictograms for emblems

`scripts/import_glyph.py` imports a pictogram as the master drawing (tight box computed, license
recorded in `emblem.json`). The 16/20/24 px patterns are still drawn by hand. The download goes
through GitHub: do it with the user's consent. Brand and application logos come through the logo
connectors (`logo_fetch.py`, `references/logo-sources.md`).

| Set | License | Grids, variants | Raw URL form |
|---|---|---|---|
| [Fluent UI System Icons](https://github.com/microsoft/fluentui-system-icons) | MIT | 12 to 48 px depending on the icon, one SVG per size; regular, filled | `…/fluentui-system-icons/main/assets/<Name>/SVG/ic_fluent_<name>_<size>_<style>.svg` (spaces encoded: `Music%20Note%202`) |
| [Material Symbols](https://github.com/google/material-design-icons) | Apache-2.0 | 20/24/40/48; outlined, rounded, sharp; filled or not | `…/material-design-icons/master/symbols/web/<name>/materialsymbols<style>/<name>[_fill1]_<size>px.svg` (a text file: `description`) |
| [Lucide](https://github.com/lucide-icons/lucide) | ISC | 24, stroke of 2 | `…/lucide/main/icons/<name>.svg` |
| [Phosphor](https://github.com/phosphor-icons/core) | MIT | viewBox 256; six weights including duotone | `…/core/main/assets/<weight>/<name>[-<weight>].svg` |
| [Tabler](https://github.com/tabler/tabler-icons) | MIT | 24, stroke of 2; outline, filled | `…/tabler-icons/main/icons/<outline\|filled>/<name>.svg` |
| [Bootstrap Icons](https://github.com/twbs/icons) | MIT | 16 grid | `…/icons/main/icons/<name>.svg` |
| [pixelarticons](https://github.com/halfmage/pixelarticons) | MIT | strict 24 | `…/pixelarticons/master/svg/<name>.svg` |
| [Simple Icons](https://github.com/simple-icons/simple-icons) | CC0 (the logos stay trademarks of their owners) | brand logos, 24 grid, one path each | `…/simple-icons/develop/icons/<slug>.svg`; slugs and brand colors in `…/develop/data/simple-icons.json` |

**Brand logos (Simple Icons).** More than 3 000 logos, but not every brand: Microsoft
Office, Outlook, Xbox, OpenAI and many Windows tools are missing; draw an evocation of those
instead (a letter for an Office application, a sphere and an X for Xbox). Avoid a logo that is
a wordmark (Intel) or a detailed drawing (MSI's dragon): unreadable below 48 px; draw a
metaphor. A logo whose brand color is black or near black takes a light grey in `obsidian`.
For use on a tile, fit the logo into half the icon's height (24 px at 48 px) and threshold
its 16/20/24 px patterns on 8, 10 and 12 px, then retouch what falls apart.

Available sizes vary from one Fluent icon to another; the list for a folder:
`https://api.github.com/repos/microsoft/fluentui-system-icons/contents/assets/<Name>/SVG`.
**Avoid Remix Icon** — its [license v1.0 (January 2026)](https://github.com/Remix-Design/RemixIcon/blob/master/License)
forbids distribution as a standalone pack and use as an application icon or logo.
Keep the license notice (MIT, Apache-2.0, ISC) with the sources if the series is shared.

## 6. Trends 2024-2026

- **Folders in the accent color, single-color engraved emblem**: Ubuntu 26.04 (stockier Yaru
  folders, fully tinted, slight relief, top highlight, engraved emblems —
  [OMG! Ubuntu](https://www.omgubuntu.co.uk/2026/03/ubuntu-2604-new-folder-icons)); macOS Tahoe
  (folder customized with a color, a symbol or an emoji — [Apple](https://support.apple.com/guide/mac-help/mchlp2313/26));
  KDE Breeze follows the accent color. GNOME refused colored folders in 2024
  ([Discourse](https://discourse.gnome.org/t/accent-colors-in-nautilus-adwaita-icon-theme/22785/2)).
- **Return of material**: Liquid Glass at Apple (June 2025; layered icons, light, dark, tinted or
  clear appearances — [Newsroom](https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/));
  macOS 27 betas make icons sharper and colors bolder
  ([TidBITS](https://tidbits.com/2026/06/22/macos-27-golden-gate-sharpens-tahoes-blurry-icons/)).
- **Microsoft 365 (October 2025)**: shapes that fold and bend, richer analogous gradients, less
  detail at small sizes (Word goes from 4 to 3 bars —
  [microsoft.design](https://microsoft.design/articles/fluid-forms-vibrant-colors/)).
- **Imposed shapes**: macOS Tahoe puts any non-square icon on a grey tile
  ([9to5Mac](https://9to5mac.com/2025/08/07/macos-26-icon-changes/)); Windows stays free (transparent background).
- **Summary**: folder hue = category color, single-tone emblem (white or engraved), rounded
  corners, discreet material (glass, analogous gradients), simplified small sizes.
