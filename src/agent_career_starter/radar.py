from __future__ import annotations

from .models import RepoSignal


POPULAR_AGENT_REPOS: tuple[RepoSignal, ...] = (
    RepoSignal(
        name="langchain-ai/langgraph",
        url="https://github.com/langchain-ai/langgraph",
        category="workflow",
        why_it_matters="Shows how serious agent systems model state, branching, and controllable workflows.",
        learn_next="Study graph nodes, edges, state, and human-in-the-loop patterns.",
        starter_idea="Build a three-step research agent with plan, search, and summarize stages.",
    ),
    RepoSignal(
        name="crewAIInc/crewAI",
        url="https://github.com/crewAIInc/crewAI",
        category="multi-agent",
        why_it_matters="Good reference for role-based multi-agent collaboration.",
        learn_next="Study agents, tasks, crews, and delegation boundaries.",
        starter_idea="Build a job-search crew with researcher, resume reviewer, and interview coach roles.",
    ),
    RepoSignal(
        name="microsoft/autogen",
        url="https://github.com/microsoft/autogen",
        category="multi-agent",
        why_it_matters="A mature reference for agent conversations and collaborative problem solving.",
        learn_next="Study conversation flows, tool use, and agent handoff patterns.",
        starter_idea="Build two agents that review and improve a project README.",
    ),
    RepoSignal(
        name="OpenHands/OpenHands",
        url="https://github.com/OpenHands/OpenHands",
        category="coding-agent",
        why_it_matters="Represents the software-engineering-agent direction many companies care about.",
        learn_next="Study issue-to-code workflows, sandboxing, patch review, and evaluation.",
        starter_idea="Build a tiny issue triage assistant that maps bug reports to likely files.",
    ),
    RepoSignal(
        name="browser-use/browser-use",
        url="https://github.com/browser-use/browser-use",
        category="browser-agent",
        why_it_matters="Browser agents are practical because many real jobs happen inside web tools.",
        learn_next="Study page actions, observations, task decomposition, and failure recovery.",
        starter_idea="Build a local demo that turns a job-search checklist into browser steps.",
    ),
    RepoSignal(
        name="openai/openai-agents-python",
        url="https://github.com/openai/openai-agents-python",
        category="agent-sdk",
        why_it_matters="A compact reference for tools, handoffs, guardrails, and tracing.",
        learn_next="Study tool definitions, structured handoffs, and trace-friendly design.",
        starter_idea="Upgrade this project with a real LLM-backed recommendation agent.",
    ),
    RepoSignal(
        name="pydantic/pydantic-ai",
        url="https://github.com/pydantic/pydantic-ai",
        category="typed-output",
        why_it_matters="Reliable agents need structured outputs, validation, and clear data contracts.",
        learn_next="Study typed responses, validation errors, and model-agnostic design.",
        starter_idea="Make this project's report output strongly typed and export it as JSON.",
    ),
    RepoSignal(
        name="continuedev/continue",
        url="https://github.com/continuedev/continue",
        category="developer-tooling",
        why_it_matters="Shows how AI coding tools fit into daily developer workflows.",
        learn_next="Study IDE integration, context gathering, and user-facing developer experience.",
        starter_idea="Add a project-health command that explains what a repo needs next.",
    ),
)


def repos_for_categories(categories: set[str], limit: int = 5) -> tuple[RepoSignal, ...]:
    selected: list[RepoSignal] = []
    preferred = ("workflow", "agent-sdk", "typed-output")

    for category in preferred:
        if category in categories:
            selected.extend(repo for repo in POPULAR_AGENT_REPOS if repo.category == category)

    for repo in POPULAR_AGENT_REPOS:
        if repo.category in categories and repo not in selected:
            selected.append(repo)

    if not selected:
        selected = list(POPULAR_AGENT_REPOS[:limit])

    return tuple(selected[:limit])
