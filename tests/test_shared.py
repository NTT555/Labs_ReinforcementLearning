import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from src.plotting import plot_rewards
from src.utils import prepare_output_dirs


class SharedTests(unittest.TestCase):
    def setUp(self):
        show = patch.object(plt, "show")
        show.start()
        self.addCleanup(show.stop)

    def tearDown(self):
        plt.close("all")

    def test_output_dirs_preserve_previous_files(self):
        with TemporaryDirectory() as root:
            lab = Path(root)
            figures, tables = prepare_output_dirs(lab)
            self.assertEqual(figures, lab / "outputs" / "figures")
            self.assertEqual(tables, lab / "outputs" / "tables")
            self.assertTrue(tables.is_dir())
            plot_rewards([1, 3, 5], 2, figures / "test.png", first_episode=1, show_stats=True)
            prepare_output_dirs(lab)
            self.assertGreater((figures / "test.png").stat().st_size, 0)
            raw, mean, *stats = plt.gca().lines
            np.testing.assert_array_equal(raw.get_xdata(), [1, 2, 3])
            np.testing.assert_array_equal(mean.get_xdata(), [2, 3])
            np.testing.assert_allclose(mean.get_ydata(), [2, 4])
            self.assertEqual([line.get_ydata()[0] for line in stats], [3, 5, 1])

    def test_original_call_and_short_series(self):
        plot_rewards([2, 4], 3, None, "Test")
        self.assertEqual(plt.gca().get_title(), "Test")
        raw, = plt.gca().lines
        np.testing.assert_array_equal(raw.get_xdata(), [0, 1])

    def test_invalid_window(self):
        with self.assertRaises(ValueError):
            plot_rewards([1], window=0)
