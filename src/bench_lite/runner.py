from dataclasses import asdict, dataclass
import math
import statistics
import subprocess
import time
from typing import List


@dataclass
class BenchmarkResult:
    name: str
    command: str
    runs: int
    min_ms: float
    mean_ms: float
    median_ms: float
    p95_ms: float
    stdev_ms: float
    times_ms: List[float]

    def to_dict(self) -> dict:
        return asdict(self)


def percentile(values: List[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = (len(ordered) - 1) * (pct / 100.0)
    lo = math.floor(idx)
    hi = math.ceil(idx)
    if lo == hi:
        return ordered[lo]
    return ordered[lo] + (ordered[hi] - ordered[lo]) * (idx - lo)


def compute_stats(name: str, command: str, times_ms: List[float]) -> BenchmarkResult:
    if not times_ms:
        raise ValueError("times_ms must contain at least one measurement.")
    stdev = statistics.stdev(times_ms) if len(times_ms) > 1 else 0.0
    return BenchmarkResult(
        name=name,
        command=command,
        runs=len(times_ms),
        min_ms=min(times_ms),
        mean_ms=statistics.mean(times_ms),
        median_ms=statistics.median(times_ms),
        p95_ms=percentile(times_ms, 95.0),
        stdev_ms=stdev,
        times_ms=times_ms,
    )


def benchmark_command(
    command: str,
    name: str = "",
    runs: int = 5,
    warmup: int = 1,
) -> BenchmarkResult:
    if runs < 1:
        raise ValueError("runs must be at least 1.")
    if warmup < 0:
        raise ValueError("warmup must be non-negative.")

    label = name or command
    for _ in range(warmup):
        subprocess.run(command, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    times_ms: List[float] = []
    for _ in range(runs):
        start = time.perf_counter()
        subprocess.run(command, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        times_ms.append(elapsed_ms)

    return compute_stats(label, command, times_ms)
