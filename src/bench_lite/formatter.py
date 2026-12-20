import json
from typing import List
from .runner import BenchmarkResult


def _fastest_mean(results: List[BenchmarkResult]) -> float:
    return min(r.mean_ms for r in results) if results else 1.0


def format_markdown(results: List[BenchmarkResult]) -> str:
    if not results:
        return "No benchmark results."
    baseline = _fastest_mean(results)
    lines = [
        "| Name | Runs | Min (ms) | Mean (ms) | Median (ms) | P95 (ms) | Stdev (ms) | Relative |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in results:
        ratio = r.mean_ms / baseline if baseline > 0 else 1.0
        lines.append(
            f"| {r.name} | {r.runs} | {r.min_ms:.2f} | {r.mean_ms:.2f} | {r.median_ms:.2f} | {r.p95_ms:.2f} | {r.stdev_ms:.2f} | {ratio:.2f}x |"
        )
    return "\n".join(lines)


def format_table(results: List[BenchmarkResult]) -> str:
    if not results:
        return "No benchmark results."
    baseline = _fastest_mean(results)
    rows = [
        ("Name", "Runs", "Min(ms)", "Mean(ms)", "Med(ms)", "P95(ms)", "Rel")
    ]
    for r in results:
        ratio = r.mean_ms / baseline if baseline > 0 else 1.0
        rows.append(
            (
                r.name[:28],
                str(r.runs),
                f"{r.min_ms:.2f}",
                f"{r.mean_ms:.2f}",
                f"{r.median_ms:.2f}",
                f"{r.p95_ms:.2f}",
                f"{ratio:.2f}x",
            )
        )
    widths = [max(len(row[i]) for row in rows) for i in range(len(rows[0]))]
    formatted = []
    for idx, row in enumerate(rows):
        line = "  ".join(val.ljust(widths[i]) for i, val in enumerate(row))
        formatted.append(line)
        if idx == 0:
            formatted.append("  ".join("-" * w for w in widths))
    return "\n".join(formatted)


def format_json(results: List[BenchmarkResult]) -> str:
    baseline = _fastest_mean(results)
    payload = []
    for r in results:
        entry = r.to_dict()
        entry["relative"] = round(r.mean_ms / baseline, 4) if baseline > 0 else 1.0
        payload.append(entry)
    return json.dumps({"results": payload}, indent=2)
