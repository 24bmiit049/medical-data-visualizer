import unittest
import medical_data_visualizer as m

class MedicalDataVisualizerTestCase(unittest.TestCase):

    def test_overweight_column(self):
        self.assertIn("overweight", m.df.columns)

    def test_cholesterol_normalized(self):
        self.assertTrue(set(m.df["cholesterol"].unique()).issubset({0, 1}))

    def test_gluc_normalized(self):
        self.assertTrue(set(m.df["gluc"].unique()).issubset({0, 1}))

    def test_draw_cat_plot(self):
        fig = m.draw_cat_plot()
        self.assertIsNotNone(fig)

    def test_draw_heat_map(self):
        fig = m.draw_heat_map()
        self.assertIsNotNone(fig)


if __name__ == "__main__":
    unittest.main()