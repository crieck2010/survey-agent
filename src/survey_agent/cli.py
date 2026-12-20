"""CLI entry point for survey-agent (JSON to stdout only; logging to stderr)."""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path
from typing import Sequence

from survey_agent import __version__
from survey_agent.run_record import verify_run_record


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="survey-agent",
        description="SurveySuite Field-to-Finish orchestration and audit CLI.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    verify_p = sub.add_parser(
        "verify-run",
        help="Verify an append-only hash-chained JSONL run record file.",
    )
    verify_p.add_argument("path", type=Path, help="Path to audit/run_<run_id>.jsonl")

    sub.add_parser(
        "check-version",
        help="Emit package and CPython version metadata as JSON.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "check-version":
        print(
            json.dumps(
                {
                    "package": "survey-agent",
                    "version": __version__,
                    "cpython_version": platform.python_version(),
                },
                sort_keys=True,
            )
        )
        return 0

    if args.command == "verify-run":
        result = verify_run_record(args.path)
        print(json.dumps(result.to_dict(), sort_keys=True))
        return result.exit_code

    sys.stderr.write(f"Unknown command: {args.command}\n")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
