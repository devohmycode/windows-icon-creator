"""3D emblems rendered by Blender for a style that sets them on its tile (captiva3d), and whole
objects carrying the emblem for the styles drawn as an object (ticket3d, denim3d).

For every drawn icon of the style (not one of its imported originals), the emblem's master is split
into its silhouette and its details, and Blender renders it once per color: the silhouette in white
plastic, the details as raised inlays of glossy plastic in a deep tone of the icon's color, unless
the emblem's emblem.json says otherwise:
    "materials": {"shape": "plastic" | "accent" | "metal" | "glass" | "#RRGGBB", "details": ...}
Renders go to _source/blender/<emblem>-<RRGGBB>.png (512 px, the emblem filling 2/2.3 of it).
Emblems drawn with strokes are skipped (Blender's SVG import gives a stroke no thickness): the
style keeps their flat emblem.

Usage:
    python emblem_3d.py render captiva3d [--force] [--only Name,Name] [--root <icons folder>]
                                                     only missing renders unless --force
    python emblem_3d.py render isometric             the emblem standing on a plinth in three-quarter
                                                     view (glossy plastic of the color, white inlays,
                                                     a dark plinth): _source/blender/iso/
    python emblem_3d.py render coin3d                white plastic, the details cut through it
                                                     instead of inlaid: _source/blender/coin/
    python emblem_3d.py render ticket3d              the whole object modeled and rendered with the
    python emblem_3d.py render denim3d               emblem on it (blender_objects.py), in tones of
                                                     the icon's color: _source/blender/ticket/,
                                                     _source/blender/denim/
Blender: the BLENDER environment variable, else the newest C:/Program Files/Blender Foundation/*.
"""
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import paths  # noqa: E402
from engine import tone  # noqa: E402

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
ROOT = paths.root()
OUT = ROOT / "_source" / "blender"


def accent_of(color: str) -> str:
    return tone(color, L=0.50, chroma=1.2)


# styles whose renders use another view of the emblem, in their own folder
VIEWS = {"isometric": "iso", "coin3d": "coin"}
# styles rendered as a whole object carrying the emblem (blender_objects.py): style -> object and folder
OBJECT_VIEWS = {"ticket3d": "ticket", "denim3d": "denim"}


def object_colors(obj: str, color: str) -> dict:
    """The tones an object takes from the icon's color."""
    tones = {"main": tone(color, L=0.56, chroma=1.12), "deep": tone(color, L=0.42, chroma=1.15),
             "light": tone(color, L=0.74, chroma=0.95), "pale": tone(color, L=0.66, chroma=0.6)}
    if obj == "ticket":   # light card, the print in a deep tone
        tones.update(deep=tone(color, L=0.28, chroma=1.0), light=tone(color, L=0.72, chroma=1.05))
    if obj == "denim":    # the cloth's two threads
        tones.update(main=tone(color, L=0.44, chroma=1.05), deep=tone(color, L=0.36, chroma=1.1),
                     pale=tone(color, L=0.56, chroma=0.95))
    return tones


def render_path(emblem: str, color: str, view: str | None = None) -> Path:
    return (OUT / view if view else OUT) / f"{emblem}-{color.lstrip('#').upper()}.png"


def emblem_dir(name: str) -> Path:
    for base in (ROOT / "_source" / "emblems", HERE.parent / "assets" / "emblems"):
        if (base / name / "master.svg").exists():
            return base / name
    raise FileNotFoundError(name)


def uses_stroke(svg_text: str) -> bool:
    return bool(re.search(r'stroke(-width)?\s*[=:]\s*"?(?!none)', svg_text.replace("stroke-linejoin", "").replace("stroke-linecap", "")))


def split(name: str) -> tuple:
    """(shape.svg, details.svg or None) for Blender, from the emblem's master."""
    root = ET.parse(emblem_dir(name) / "master.svg").getroot()
    out = []
    for part in ("shape", "details"):
        svg = ET.Element(f"{{{NS}}}svg", {"viewBox": root.get("viewBox")})
        count = 0
        for g in root.iter(f"{{{NS}}}g"):
            if g.get("id") == part:
                g.set("fill", "#000000")
                svg.append(g)
                count += len(list(g))
        path = OUT / "svg" / name / f"{part}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        ET.ElementTree(svg).write(path, xml_declaration=True, encoding="utf-8")
        out.append(path if count else None)
    return out[0], out[1]


def blender_exe() -> str:
    if os.environ.get("BLENDER"):
        return os.environ["BLENDER"]
    found = sorted(Path("C:/Program Files/Blender Foundation").glob("Blender*/blender.exe"),
                   key=lambda p: [int(x) for x in re.findall(r"\d+", p.parent.name)] or [0])
    if not found:
        sys.exit("Blender not found: install it (doctor.ps1 -Feature 3d) or set BLENDER to blender.exe")
    return str(found[-1])


def main() -> None:
    global ROOT, OUT
    if len(sys.argv) < 3 or sys.argv[1] != "render":
        sys.exit(__doc__)
    style, force = sys.argv[2], "--force" in sys.argv
    if "--root" in sys.argv[:-1]:
        ROOT = paths.set_root(paths.resolve_root(sys.argv[sys.argv.index("--root") + 1]))
        OUT = ROOT / "_source" / "blender"
    thing = OBJECT_VIEWS.get(style)
    view = VIEWS.get(style) or thing
    only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv[:-1] else None
    series = json.loads((ROOT / "_source" / "series.json").read_text(encoding="utf-8"))
    originals = series.get("imports", {}).get(style, {}).get("icons", {})
    jobs, skipped, have = [], [], 0
    seen = set()
    for name, entry in series["icons"].items():
        if name in originals or (only and name not in only):
            continue
        emblem, color = entry["emblem"], entry["color"]
        out = render_path(emblem, color, view)
        if (emblem, color) in seen:
            continue
        seen.add((emblem, color))
        master = (emblem_dir(emblem) / "master.svg").read_text(encoding="utf-8")
        if uses_stroke(master):
            skipped.append(emblem)
            continue
        if out.exists() and not force:
            have += 1
            continue
        meta_file = emblem_dir(emblem) / "emblem.json"
        mats = json.loads(meta_file.read_text(encoding="utf-8")).get("materials", {}) if meta_file.exists() else {}
        shape, details = split(emblem)
        job = {"shape": str(shape), "details": str(details) if details else None, "out": str(out),
               "size": 512, "accent": accent_of(color),
               "shape_mat": mats.get("shape", "plastic"), "details_mat": mats.get("details", "accent")}
        if thing:            # the whole object, in tones of the icon's color
            job = {"object": thing, "shape": str(shape), "details": str(details) if details else None,
                   "out": str(out), "size": 512, "colors": object_colors(thing, color)}
        if view == "coin":   # white plastic with its details cut through, the coin showing in them
            job.update(details_mode="cut")
        if view == "iso":
            job.update(view="iso", accent=tone(color, L=0.60, chroma=1.2), shape_mat="accent",
                       details_mat="plastic", plinth_mat=tone(color, L=0.30, chroma=0.45))
        jobs.append(job)
    print(f"{len(jobs)} to render, {have} already rendered, {len(set(skipped))} emblems drawn with strokes "
          f"kept flat: {', '.join(sorted(set(skipped)))}")
    if not jobs:
        return
    (OUT / view if view else OUT).mkdir(parents=True, exist_ok=True)
    if not run_jobs(jobs, OUT / "jobs.json", "blender_objects.py" if thing else "blender_emblems.py"):
        sys.exit(1)


def run_jobs(jobs: list, job_file: Path, script: str = "blender_emblems.py") -> bool:
    """Renders the jobs in one Blender run of `script` and reports each one; False if any failed or went
    unreported. Blender prints an operator's error without ending its line (an SVG it cannot
    read), so a job's DONE or FAILED marker is looked for anywhere in the output, not only at the
    start of a line, and a job with no marker at all counts as failed."""
    job_file.write_text(json.dumps(jobs, indent=1), encoding="utf-8")
    proc = subprocess.run([blender_exe(), "-b", "--factory-startup", "--python", str(HERE / script),
                           "--", str(job_file)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    text = proc.stdout.replace("DONE ", "\nDONE ").replace("FAILED ", "\nFAILED ")
    lines = text.splitlines()
    done, failed = [], {}
    for job in jobs:
        out = job["out"]
        if any(l.startswith(f"DONE {out}") for l in lines):
            done.append(out)
            continue
        why = next((l[len(f"FAILED {out}"):].strip() for l in lines if l.startswith(f"FAILED {out}")),
                   "no report from Blender")
        failed[out] = why
    print(f"rendered {len(done)}, failed {len(failed)}")
    for out, why in failed.items():
        print(f"  {Path(out).name}: {why[-400:]}")
    if failed and (proc.returncode or not done):
        print(proc.stderr[-2000:])
    return not failed


if __name__ == "__main__":
    main()
