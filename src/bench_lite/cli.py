import argparse
import sys
from typing import List, Optional
from .formatter import format_json, format_markdown, format_table
from .runner import benchmark_command


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="bench-lite", description="Benchmark shell commands and compare results.")
    parser.add_argument("commands", nargs="+", help="Shell commands to benchmark.")
    parser.add_argument("--runs", type=int, default=5, help="Number of timed runs per command.")
    parser.add_argument("--warmup", type=int, default=1, help="Number of warmup runs per command.")
    parser.add_argument("--format", choices=["table", "markdown", "json"], default="table", help="Output format.")
    parser.add_argument("--name", action="append", default=[], help="Custom label for each command.")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    results = []
    for idx, cmd in enumerate(args.commands):
        label = args.name[idx] if idx < len(args.name) else cmd
        results.append(benchmark_command(cmd, name=label, runs=args.runs, warmup=args.warmup))

    if args.format == "markdown":
        print(format_markdown(results))
    elif args.format == "json":
        print(format_json(results))
    else:
        print(format_table(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
