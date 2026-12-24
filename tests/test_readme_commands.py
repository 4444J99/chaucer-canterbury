"""Every CLI command the README documents must be accepted by the real parser."""

from __future__ import annotations

import shlex
from pathlib import Path

from chaucer_canterbury.cli import build_parser

README = Path(__file__).resolve().parents[1] / "README.md"


def documented_commands() -> list[list[str]]:
    return [
        shlex.split(line, comments=True)[1:]
        for line in README.read_text(encoding="utf-8").splitlines()
        if line.startswith("chaucer-canterbury ")
    ]


def test_readme_documents_commands() -> None:
    assert documented_commands()


def test_readme_commands_parse() -> None:
    parser = build_parser()
    for argv in documented_commands():
        parser.parse_args(argv)
