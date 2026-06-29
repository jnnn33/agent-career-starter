from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .planner import build_report, render_json, render_markdown


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="agent-career-starter",
        description="Analyze an AI agent job goal and generate a portfolio learning plan.",
    )
    parser.add_argument(
        "role_goal",
        nargs="?",
        help="Target job description or short role goal.",
    )
    parser.add_argument(
        "--job-file",
        type=Path,
        help="Path to a text file containing a job description.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print the report as JSON for tools and automations.",
    )
    args = parser.parse_args(argv)

    configure_output_encoding()
    role_goal = read_goal(args.role_goal, args.job_file)
    report = build_report(role_goal)
    if args.json:
        print(render_json(report))
    else:
        print(render_markdown(report))
    return 0


def configure_output_encoding() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")


def read_goal(role_goal: str | None, job_file: Path | None) -> str:
    if job_file:
        return job_file.read_text(encoding="utf-8-sig")
    if role_goal:
        return role_goal.lstrip("\ufeff")
    return (
        "AI Agent engineer role focused on Python, tool calling, RAG, "
        "multi-agent orchestration, GitHub workflows, and evaluation."
    )