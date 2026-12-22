"""Tests de contraste.py. Correr con: python -m unittest discover -s <carpeta de scripts>."""

import io
import sys
import unittest
from contextlib import redirect_stdout
from unittest import mock

import contraste as c


class ParseColor(unittest.TestCase):
    def test_hex_and_named_are_opaque(self):
        self.assertEqual(c.parse_color("#fff"), (255, 255, 255, 1.0))
        self.assertEqual(c.parse_color("#2563EB"), (37, 99, 235, 1.0))
        self.assertEqual(c.parse_color("white"), (255, 255, 255, 1.0))

    def test_rgb_and_rgba(self):
        self.assertEqual(c.parse_color("rgb(138, 138, 138)"), (138, 138, 138, 1.0))
        self.assertEqual(c.parse_color("rgba(0,0,0,0.5)"), (0, 0, 0, 0.5))
        self.assertEqual(c.parse_color("rgb(0 0 0 / 50%)"), (0, 0, 0, 0.5))
        self.assertEqual(c.parse_color("rgba(0,0,0,.5)"), (0, 0, 0, 0.5))

    def test_hex_alpha_is_kept(self):
        self.assertEqual(c.parse_color("#00000080")[3], round(0x80 / 255, 4))
        self.assertEqual(c.parse_color("#0008")[3], round(0x88 / 255, 4))

    def test_out_of_range_channel_is_rejected(self):
        with self.assertRaises(ValueError):
            c.parse_color("rgb(300,0,0)")
        with self.assertRaises(ValueError):
            c.parse_color("rgba(0,0,0,1.5)")

    def test_trailing_garbage_is_rejected(self):
        with self.assertRaises(ValueError):
            c.parse_color("rgb(1,2,3)xyz")
        with self.assertRaises(ValueError):
            c.parse_color("#12345")


class Contrast(unittest.TestCase):
    def test_reference_ratios(self):
        self.assertAlmostEqual(c.contrast_ratio((0, 0, 0), (255, 255, 255)), 21.0, places=2)
        self.assertAlmostEqual(c.contrast_ratio((118, 118, 118), (255, 255, 255)), 4.54, places=2)

    def test_translucent_foreground_is_composited_over_background(self):
        fg, bg = c.resolve_colors("rgba(0,0,0,0.5)", "#fff")
        self.assertEqual(bg, (255, 255, 255))
        self.assertEqual(fg, (128, 128, 128))

    def test_translucent_background_is_rejected(self):
        with self.assertRaises(ValueError):
            c.resolve_colors("#000", "rgba(255,255,255,0.5)")


class Formatting(unittest.TestCase):
    def test_failing_ratio_never_displays_as_passing(self):
        self.assertEqual(c.fmt_ratio(4.497), "4.49")
        self.assertEqual(c.fmt_gap(4.5, 4.497), "0.01")

    def test_focus_label_cites_only_1_4_11(self):
        out = io.StringIO()
        with redirect_stdout(out):
            c.report("#767676", "#fff")
        self.assertIn("SC 1.4.11", out.getvalue())
        self.assertNotIn("2.4.11", out.getvalue())


class Size(unittest.TestCase):
    def test_valid_size_is_parsed(self):
        self.assertEqual(c.parse_size("20"), 20.0)
        self.assertEqual(c.parse_size("18.66"), 18.66)

    def test_nonsense_size_is_rejected(self):
        for bad in ("0", "-5", "inf", "-inf", "nan", "abc", ""):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                c.parse_size(bad)

    def test_large_text_thresholds(self):
        self.assertTrue(c.is_large_text(24, False))
        self.assertFalse(c.is_large_text(23.9, False))
        self.assertTrue(c.is_large_text(18.66, True))
        self.assertFalse(c.is_large_text(18.6, True))

    def test_cli_rejects_infinite_size(self):
        out = io.StringIO()
        argv = ["contraste.py", "#777", "#fff", "--size", "inf"]
        with mock.patch.object(sys, "argv", argv), redirect_stdout(out):
            with self.assertRaises(SystemExit) as cm:
                c.main()
        self.assertEqual(cm.exception.code, 1)
        self.assertNotIn("PASA", out.getvalue())


if __name__ == "__main__":
    unittest.main()
