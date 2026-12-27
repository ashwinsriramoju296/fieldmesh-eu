import unittest

from eudeploy.mesh_quality import mesh_report

CUBE_TRIANGLES = [
    ((0, 0, 0), (1, 1, 0), (1, 0, 0)),
    ((0, 0, 0), (0, 1, 0), (1, 1, 0)),
    ((0, 0, 1), (1, 0, 1), (1, 1, 1)),
    ((0, 0, 1), (1, 1, 1), (0, 1, 1)),
    ((0, 0, 0), (1, 0, 0), (1, 0, 1)),
    ((0, 0, 0), (1, 0, 1), (0, 0, 1)),
    ((1, 1, 0), (0, 1, 0), (0, 1, 1)),
    ((1, 1, 0), (0, 1, 1), (1, 1, 1)),
    ((0, 0, 0), (0, 0, 1), (0, 1, 1)),
    ((0, 0, 0), (0, 1, 1), (0, 1, 0)),
    ((1, 0, 0), (1, 1, 0), (1, 1, 1)),
    ((1, 0, 0), (1, 1, 1), (1, 0, 1)),
]

SQUARE_TRIANGLES = [
    ((0, 0, 0), (1, 0, 0), (1, 1, 0)),
    ((0, 0, 0), (1, 1, 0), (0, 1, 0)),
]


class MeshQualityTest(unittest.TestCase):
    def test_counts_and_bounds(self):
        r = mesh_report(CUBE_TRIANGLES)
        self.assertEqual(r["triangle_count"], 12)
        self.assertEqual(r["vertex_count"], 8)
        self.assertEqual(r["bounds"], ((0, 0, 0), (1, 1, 1)))

    def test_square_area(self):
        r = mesh_report(SQUARE_TRIANGLES)
        self.assertAlmostEqual(r["surface_area"], 1.0)

    def test_cube_volume_and_area(self):
        r = mesh_report(CUBE_TRIANGLES)
        self.assertAlmostEqual(r["enclosed_volume"], 1.0)
        self.assertAlmostEqual(r["surface_area"], 6.0)

    def test_closed_mesh_is_watertight(self):
        self.assertTrue(mesh_report(CUBE_TRIANGLES)["watertight"])

    def test_open_mesh_is_not_watertight(self):
        self.assertFalse(mesh_report(SQUARE_TRIANGLES)["watertight"])

    def test_flat_mesh_has_zero_volume(self):
        self.assertEqual(mesh_report(SQUARE_TRIANGLES)["enclosed_volume"], 0.0)


if __name__ == "__main__":
    unittest.main()
