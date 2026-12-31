#!/usr/bin/env python3
"""Validate the supported subset of OpenAI agent YAML metadata."""

from __future__ import annotations

import sys
from pathlib import Path

from validate_skill import parse_openai_agent_metadata


def main() -> int:
    failures: list[str] = []
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    paths = sorted(root.glob("skills/*/agents/openai.yaml"))
    if not paths:
        failures.append(f"No skills/*/agents/openai.yaml files found in {root}")
    for path in paths:
        _, metadata_failures = parse_openai_agent_metadata(path.read_text(encoding="utf-8"))
        failures.extend(f"{path}: {failure}" for failure in metadata_failures)
    if failures:
        for failure in failures:
            print(failure, file=sys.stderr)
        return 1
    print("YAML metadata ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
