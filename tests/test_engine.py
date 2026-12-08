# -*- coding: utf-8 -*-
"""Unit tests for engine.py: OKLCH colors, contrast, and ICO read/write/inspect."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "icon-creator" / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import engine  # noqa: E402


class TestColors(unittest.TestCase):
    def test_hex_rgb_roundtrip(self):
        for color in ("#000000", "#FFFFFF", "#3E63DD", "#E5484D", "#30A46C"):
            self.assertEqual(engine.rgb_hex(engine.hex_rgb(color)), color)

    def test_oklch_roundtrip(self):
        for color in ("#3E63DD", "#E5484D", "#30A46C", "#F5B640"):
            L, C, h = engine.oklch(color)
            back = engine.from_oklch(L, C, h)
            r1, g1, b1 = (round(v * 255) for v in engine.hex_rgb(color))
            r2, g2, b2 = (round(v * 255) for v in engine.hex_rgb(back))
            self.assertLessEqual(max(abs(r1 - r2), abs(g1 - g2), abs(b1 - b2)), 2)

    def test_from_oklch_clamps_out_of_gamut(self):
        out = engine.from_oklch(0.95, 0.4, 140.0)
        self.assertRegex(out, r"^#[0-9A-F]{6}$")

    def test_mix_endpoints(self):
        self.assertEqual(engine.mix("#3E63DD", "#E5484D", 0.0), "#3E63DD")
        self.assertEqual(engine.mix("#3E63DD", "#E5484D", 1.0), "#E5484D")

    def test_contrast_share(self):
        black = Image.new("RGBA", (16, 16), (0, 0, 0, 255))
        white = Image.new("RGBA", (16, 16), (255, 255, 255, 255))
        empty = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
        self.assertAlmostEqual(engine.contrast_share(black, (255, 255, 255)), 1.0)
        self.assertAlmostEqual(engine.contrast_share(white, (255, 255, 255)), 0.0)
        self.assertAlmostEqual(engine.contrast_share(empty, (255, 255, 255)), 0.0)


class TestIcoFormat(unittest.TestCase):
    def test_write_read_inspect_ico(self):
        sizes = (16, 32, 48, 256)
        images = {}
        for s in sizes:
            im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
            for y in range(2, s - 2):
                for x in range(2, s - 2):
                    im.putpixel((x, y), (62, 99, 221, 255))
            images[s] = im

        with tempfile.TemporaryDirectory() as tmp:
            ico = Path(tmp) / "Sample.ico"
            engine.write_ico(ico, images)
            entries = engine.inspect_ico(ico)
            self.assertEqual([(w, h, fmt) for w, h, _, fmt, _ in entries],
                             [(16, 16, "BMP"), (32, 32, "BMP"), (48, 48, "BMP"), (256, 256, "PNG")])
            loaded = engine.read_ico(ico)
            self.assertEqual(sorted(loaded), list(sizes))
            for s in sizes:
                self.assertEqual(loaded[s].tobytes(), images[s].tobytes())

    def test_write_ico_rejects_oversized_image(self):
        big = Image.new("RGBA", (512, 512), (255, 0, 0, 255))
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                engine.write_ico(Path(tmp) / "Bad.ico", {512: big})


if __name__ == "__main__":
    unittest.main()
