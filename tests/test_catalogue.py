import unittest
from working_populate import definitions, dimensions, identity, SEATS
from working_scad import grid, source
from working_diagram import coordinates


class PlateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parts = definitions()

    def test_coverage(self):
        expected = {identity(w,h,k) for w in range(2,9) for h in range(2,9) for k in SEATS}
        self.assertEqual(len(self.parts),196)
        self.assertEqual({identity(p["width"],p["height"],p["fastener"]) for p in self.parts},expected)

    def test_grid(self):
        for p in self.parts:
            points = list(grid(p))
            count = p["width"]+2*p["height"]-2
            self.assertEqual(len(set(pt[:2] for pt in points)),2*count-1)
            self.assertEqual(sum(d==6.5 for _,_,d in points),count)
            self.assertEqual(len(coordinates(p).splitlines()),2*count+2)

    def test_small_and_large(self):
        self.assertEqual(dimensions(self.parts[0])["gap_mm"],1)
        self.assertEqual(dimensions(self.parts[-1])["mount_pitch_mm"],135)
        self.assertEqual(dimensions(self.parts[-1])["height_mm"],149)

    def test_actual_bores(self):
        self.assertEqual([dimensions(p)["bore_mm"] for p in self.parts[:4]],[4.25,5.75,5.5,6.5])
        for p in self.parts[:4]:
            self.assertEqual(source(p).count("r1 ="),0 if p["fastener"]=="m6_bolt" else 2)

    def test_unmatched_filter(self):
        with self.assertRaises(ValueError):
            definitions(filter="unknown_screw")
