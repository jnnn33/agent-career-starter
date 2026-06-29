from __future__ import annotations

import json
import re
from dataclasses import asdict

from .models import CareerReport, JobComparison, NamedCareerReport, SkillSignal, SkillTrend
from .radar import repos_for_categories


SKILL_CATALOG = {
    "Python engineering": {
        "keywords": ("python", "backend", "api", "fastapi", "package", "testing", "pytest"),
        "category": "developer-tooling",
        "why": "Most agent jobs still expect clean Python code, tests, and readable project structure.",
        "practice": "Package this project, add tests, and keep the README clear.",
    },
    "Tool calling": {
        "keywords": ("tool calling", "tool", "function calling", "api call", "plugin", "external tool", "action"),
        "category": "agent-sdk",
        "why": "Agents become useful when they can call tools instead of only chatting.",
        "practice": "Add one tool that reads a local job description and one tool that exports a report.",
    },
    "RAG and knowledge retrieval": {
        "keywords": ("rag", "retrieval", "vector", "embedding", "knowledge base", "search"),
        "category": "workflow",
        "why": "Many production agent systems rely on retrieving reliable context before answering.",
        "practice": "Save notes from agent repos and retrieve the most relevant notes for a target role.",
    },
    "Multi-agent orchestration": {
        "keywords": ("multi-agent", "multi agent", "crew", "autogen", "handoff", "orchestration"),
        "category": "multi-agent",
        "why": "Complex tasks often need multiple roles, state, and handoffs.",
        "practice": "Split this planner into researcher, skill mapper, and roadmap writer components.",
    },
    "Browser automation": {
        "keywords": ("browser", "web automation", "playwright", "selenium", "web task"),
        "category": "browser-agent",
        "why": "Browser agents connect language models to real websites and business workflows.",
        "practice": "Create a safe local browser demo that fills a sample job-tracking form.",
    },
    "Software engineering agents": {
        "keywords": ("coding agent", "software engineer", "code agent", "debug", "pull request", "github"),
        "category": "coding-agent",
        "why": "Companies want agents that can understand issues, edit code, run tests, and explain changes.",
        "practice": "Add a command that scans a small repo and suggests the next improvement.",
    },
    "Evaluation and observability": {
        "keywords": ("eval", "evaluation", "benchmark", "trace", "observability", "quality"),
        "category": "typed-output",
        "why": "A production agent must be measurable, debuggable, and repeatable.",
        "practice": "Add simple scoring rules and save generated reports for comparison.",
    },
}


def build_report(role_goal: str) -> CareerReport:
    clean_goal = role_goal.strip() or "AI Agent engineer"
    matched_skills = score_skills(clean_goal)
    categories = {skill_to_category(skill.name) for skill in matched_skills}
    repos = repos_for_categories(categories, limit=5)

    return CareerReport(
        role_goal=clean_goal,
        matched_skills=tuple(matched_skills),
        learning_repos=repos,
        portfolio_plan=build_portfolio_plan(matched_skills),
        next_actions=(
            "Create a GitHub repository named agent-career-starter.",
            "Push this local project as the first commit.",
            "Open the README and rewrite the first paragraph in your own words.",
            "Pick one recommended repo and write a short study note in docs/learning_path.md.",
        ),
    )


def build_comparison(job_descriptions: dict[str, str]) -> JobComparison:
    named_reports = tuple(
        NamedCareerReport(name=name, report=build_report(description))
        for name, description in sorted(job_descriptions.items())
    )
    trends = build_skill_trends(named_reports)
    categories = {skill_to_category(trend.name) for trend in trends[:5]}

    return JobComparison(
        job_reports=named_reports,
        shared_skill_trends=trends,
        recommended_repos=repos_for_categories(categories, limit=5),
        next_actions=(
            "Save at least three real job descriptions in examples/job_descriptions.",
            "Compare the shared_skill_trends section before choosing your next portfolio feature.",
            "Pick the top repeated skill and build one small demo that proves it.",
        ),
    )


def score_skills(text: str) -> list[SkillSignal]:
    normalized = normalize(text)
    signals: list[SkillSignal] = []

    for name, config in SKILL_CATALOG.items():
        matched_terms = tuple(
            keyword for keyword in config["keywords"] if normalize(keyword) in normalized
        )
        base_score = len(matched_terms) * 2
        score = base_score if base_score else 1
        signals.append(
            SkillSignal(
                name=name,
                score=score,
                matched_terms=matched_terms,
                why_it_matters=str(config["why"]),
                next_practice=str(config["practice"]),
            )
        )

    return sorted(signals, key=lambda signal: (-signal.score, signal.name))[:5]


def build_skill_trends(named_reports: tuple[NamedCareerReport, ...]) -> tuple[SkillTrend, ...]:
    totals: dict[str, dict[str, object]] = {}

    for named_report in named_reports:
        for skill in named_report.report.matched_skills:
            current = totals.setdefault(
                skill.name,
                {
                    "appearances": 0,
                    "total_score": 0,
                    "matched_terms": set(),
                    "next_practice": skill.next_practice,
                },
            )
            current["appearances"] = int(current["appearances"]) + 1
            current["total_score"] = int(current["total_score"]) + skill.score
            terms = current["matched_terms"]
            if isinstance(terms, set):
                terms.update(skill.matched_terms)

    trends = [
        SkillTrend(
            name=name,
            appearances=int(data["appearances"]),
            total_score=int(data["total_score"]),
            matched_terms=tuple(sorted(data["matched_terms"])) if isinstance(data["matched_terms"], set) else (),
            next_practice=str(data["next_practice"]),
        )
        for name, data in totals.items()
    ]
    return tuple(sorted(trends, key=lambda trend: (-trend.appearances, -trend.total_score, trend.name)))


def build_portfolio_plan(skills: list[SkillSignal]) -> tuple[str, ...]:
    top_skills = ", ".join(skill.name for skill in skills[:3])
    return (
        f"Week 1: Make the project easy to run and explain. Focus: {top_skills}.",
        "Week 2: Add one realistic input source, such as saved job descriptions or repo notes.",
        "Week 3: Add one agent-like loop: plan, act, observe, and improve the recommendation.",
        "Week 4: Add evaluation examples and a GitHub Actions workflow for tests.",
    )


def skill_to_category(skill_name: str) -> str:
    return str(SKILL_CATALOG[skill_name]["category"])


def normalize(text: str) -> str:
    lowered = text.lower()
    return re.sub(r"\s+", " ", lowered)


def render_markdown(report: CareerReport) -> str:
    lines = [
        "# Agent Career Report",
        "",
        f"Target role: {report.role_goal}",
        "",
        "## Skill radar",
    ]

    for skill in report.matched_skills:
        terms = ", ".join(skill.matched_terms) if skill.matched_terms else "general relevance"
        lines.extend(
            [
                f"- {skill.name} ({skill.score}/10)",
                f"  - Evidence: {terms}",
                f"  - Why: {skill.why_it_matters}",
                f"  - Practice: {skill.next_practice}",
            ]
        )

    lines.extend(["", "## Repos to study"])
    for repo in report.learning_repos:
        lines.extend(
            [
                f"- [{repo.name}]({repo.url})",
                f"  - Learn: {repo.learn_next}",
                f"  - Starter idea: {repo.starter_idea}",
            ]
        )

    lines.extend(["", "## Portfolio plan"])
    lines.extend(f"- {item}" for item in report.portfolio_plan)

    lines.extend(["", "## Next actions"])
    lines.extend(f"- {item}" for item in report.next_actions)

    return "\n".join(lines)


def render_json(report: CareerReport) -> str:
    return json.dumps(asdict(report), ensure_ascii=False, indent=2)


def render_comparison_markdown(comparison: JobComparison) -> str:
    lines = [
        "# Job Comparison Report",
        "",
        f"Compared jobs: {len(comparison.job_reports)}",
        "",
        "## Shared skill trends",
    ]

    for trend in comparison.shared_skill_trends:
        terms = ", ".join(trend.matched_terms) if trend.matched_terms else "general relevance"
        lines.extend(
            [
                f"- {trend.name}",
                f"  - Appears in: {trend.appearances} job(s)",
                f"  - Total score: {trend.total_score}",
                f"  - Evidence: {terms}",
                f"  - Practice: {trend.next_practice}",
            ]
        )

    lines.extend(["", "## Recommended repos"])
    for repo in comparison.recommended_repos:
        lines.extend(
            [
                f"- [{repo.name}]({repo.url})",
                f"  - Learn: {repo.learn_next}",
                f"  - Starter idea: {repo.starter_idea}",
            ]
        )

    lines.extend(["", "## Compared files"])
    lines.extend(f"- {named_report.name}" for named_report in comparison.job_reports)

    lines.extend(["", "## Next actions"])
    lines.extend(f"- {item}" for item in comparison.next_actions)

    return "\n".join(lines)


def render_comparison_json(comparison: JobComparison) -> str:
    return json.dumps(asdict(comparison), ensure_ascii=False, indent=2)