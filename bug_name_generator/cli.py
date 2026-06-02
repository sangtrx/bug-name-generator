from __future__ import annotations

import argparse
import random

from .generator import generate_name


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate dramatic bug names.")
    parser.add_argument("--count", type=int, default=1, help="How many names to generate")
    parser.add_argument("--seed", type=int, help="Random seed for repeatability")
    return parser


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    rng = random.Random(args.seed)
    for _ in range(max(1, args.count)):
        print(generate_name(rng))
