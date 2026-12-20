# bench-lite

Zero-dependency Python CLI tool for benchmarking commands across repeated runs and exporting clean Markdown or JSON comparison tables.

## Features

- Runs warmup iterations before timing
- Reports min, mean, median, p95, standard deviation, and relative speedup
- Outputs plain terminal tables, GitHub-ready Markdown tables, or JSON
- Zero external dependencies

## Usage

```bash
python3 -m bench_lite "python3 -c 'sum(range(100000))'" "python3 -c 'sum(i for i in range(100000))'" --runs 10 --warmup 2 --format markdown
```

Options:

- `--runs N`: timed runs per command (default: `5`)
- `--warmup N`: untimed warmup runs per command (default: `1`)
- `--format {table,markdown,json}`: output format (default: `table`)
- `--name LABEL`: custom label for a command (repeatable, matches command order)

## Development

```bash
PYTHONPATH=src python3 -m unittest tests/test_bench.py
```

## License

MIT
