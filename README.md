# windows-icon-creator

An agent skill ([SKILL.md](https://agentskills.io) format, installable with
[`npx skills add`](https://github.com/anthropics/skills)) that creates sharp Windows icons.

[`icon-creator`](skills/icon-creator/SKILL.md) draws `.ico` icons from 16 to 256 px, each size
with its own drawing: folders, application tiles, file types, drives, one series in a shared
style. It builds them, checks them against the real Windows loader, judges them on the user's own
desktop and Explorer backgrounds, and applies them (folders, programs, file types, drives, system
objects) in a recorded, reversible way. It turns colored logos into one-color pictograms, fetches
brand logos through consent-based connectors, invents new styles from one reference icon or
image, and inventories what can get an icon on the PC.

## Install

```
npx skills add devohmycode/windows-icon-creator
```

## Requirements

Windows 10 or 11; Python 3.10+ with Pillow; Microsoft Edge or Chrome (headless SVG rendering);
PowerShell. Optional: `resvg-py` (native Rust SVG renderer, used only with `--renderer resvg`),
vtracer (PNG logos to pictograms), Blender 4.2+ (3D emblems).
`skills/icon-creator/scripts/doctor.ps1` checks all of this, prints the exact fix for anything
missing, and installs the components you name (`-Install`), with your consent.

## A first icon

From any folder that will hold the icons:

```
python <skills>/icon-creator/scripts/folder_icons.py Text --emblem text --color "#3E63DD" --shape file
python <skills>/icon-creator/scripts/folder_icons.py Text --prototype
```

The first command builds `Text.ico` in every size; the second opens a preview sheet so the icon
can be judged before anything is applied. Icons are applied only when the user asks and names
the target.

## Related projects

Two other skills build on icon-creator's rendering engine and styles. Each lives in its own
repository; install them beside this one (`npx skills add` puts every skill in the same skills
folder, where they find icon-creator):

| Repository | Skill |
|---|---|
| [`windows-cursor-creator`](https://github.com/devohmycode/windows-cursor-creator) | mouse cursor sets (`.cur`, `.ani`, `install.inf`) in every icon style |
| [`windows-wallpaper-creator`](https://github.com/devohmycode/windows-wallpaper-creator) | wallpapers per screen size and a `.theme` per style |

icon-creator does not need them.

## Layout

```
skills/icon-creator/   SKILL.md, scripts/, references/, connectors/, assets/
tools/                 release checks (check_release.py, check_skills.py)
```

Everything the skill writes to disk is in English; agents reply in the user's language.
Downloads (brand logos, free icon themes) happen only with the user's consent, in agreed
batches, and each third-party asset keeps its license and credit.

## License

MIT (see [LICENSE](LICENSE)). Third-party pictograms and themes the skill downloads on request
keep their own licenses and are credited where they are used.
