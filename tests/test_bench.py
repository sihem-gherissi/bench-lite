import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from bench_lite import benchmark_command, compute_stats, format_json, format_markdown, format_table


class TestBenchLite(unittest.TestCase):
    def test_compute_stats(self):
        res = compute_stats("fast", "echo 1", [10.0, 20.0, 30.0, 40.0])
        self.assertEqual(res.runs, 4)
        self.assertEqual(res.min_ms, 10.0)
        self.assertEqual(res.mean_ms, 25.0)
        self.assertEqual(res.median_ms, 25.0)
        self.assertGreater(res.p95_ms, 30.0)
        self.assertGreater(res.stdev_ms, 0.0)

    def test_formatters(self):
        r1 = compute_stats("A", "cmd-a", [10.0, 10.0])
        r2 = compute_stats("B", "cmd-b", [20.0, 20.0])
        md = format_markdown([r1, r2])
        self.assertIn("| A |", md)
        self.assertIn("2.00x", md)

        table = format_table([r1, r2])
        self.assertIn("Mean(ms)", table)

        parsed = json.loads(format_json([r1, r2]))
        self.assertEqual(parsed["results"][1]["relative"], 2.0)

    def test_benchmark_command_runs(self):
        res = benchmark_command(f'"{sys.executable}" -c "pass"', name="noop", runs=2, warmup=1)
        self.assertEqual(res.name, "noop")
        self.assertEqual(res.runs, 2)
        self.assertGreaterEqual(res.min_ms, 0.0)


if __name__ == "__main__":
    unittest.main()
