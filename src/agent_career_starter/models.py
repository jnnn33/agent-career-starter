from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RepoSignal:
    name: str
    url: str
    category: str
    why_it_matters: str
    learn_next: str
    starter_idea: str


@dataclass(frozen=True)
class SkillSignal:
    name: str
    score: int
    matched_terms: tuple[str, ...]
    why_it_matters: str
    next_practice: str


@dataclass(frozen=True)
class CareerReport:
    role_goal: str
    matched_skills: tuple[SkillSignal, ...]
    learning_repos: tuple[RepoSignal, ...]
    portfolio_plan: tuple[str, ...]
    next_actions: tuple[str, ...]


@dataclass(frozen=True)
class NamedCareerReport:
    name: str
    report: CareerReport


@dataclass(frozen=True)
class SkillTrend:
    name: str
    appearances: int
    total_score: int
    matched_terms: tuple[str, ...]
    next_practice: str


@dataclass(frozen=True)
class JobComparison:
    job_reports: tuple[NamedCareerReport, ...]
    shared_skill_trends: tuple[SkillTrend, ...]
    recommended_repos: tuple[RepoSignal, ...]
    next_actions: tuple[str, ...]