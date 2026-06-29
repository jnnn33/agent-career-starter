import json
import unittest

from agent_career_starter.planner import (
    build_comparison,
    build_report,
    render_comparison_json,
    render_comparison_markdown,
    render_json,
    render_markdown,
)


class PlannerTests(unittest.TestCase):
    def test_build_report_prioritizes_matching_skills(self):
        report = build_report("Python RAG tool calling browser automation GitHub evaluation")
        skill_names = [skill.name for skill in report.matched_skills]

        self.assertIn("Python engineering", skill_names)
        self.assertIn("Tool calling", skill_names)
        self.assertIn("Browser automation", skill_names)
        self.assertTrue(report.learning_repos)

    def test_render_markdown_contains_repos_and_actions(self):
        report = build_report("multi-agent orchestration and coding agent")
        markdown = render_markdown(report)

        self.assertIn("# Agent Career Report", markdown)
        self.assertIn("Repos to study", markdown)
        self.assertIn("Next actions", markdown)

    def test_render_json_contains_structured_report(self):
        report = build_report("RAG tool calling evaluation")
        payload = json.loads(render_json(report))

        self.assertEqual(payload["role_goal"], "RAG tool calling evaluation")
        self.assertIn("matched_skills", payload)
        self.assertIn("learning_repos", payload)
        self.assertIsInstance(payload["matched_skills"], list)

    def test_build_comparison_finds_shared_skill_trends(self):
        comparison = build_comparison(
            {
                "agent-platform": "Python tool calling RAG evaluation",
                "browser-agent": "Python browser automation tool calling evaluation",
            }
        )
        trend_names = [trend.name for trend in comparison.shared_skill_trends[:3]]

        self.assertIn("Python engineering", trend_names)
        self.assertIn("Evaluation and observability", trend_names)
        self.assertTrue(comparison.recommended_repos)

    def test_render_comparison_outputs_markdown_and_json(self):
        comparison = build_comparison(
            {
                "agent-platform": "Python tool calling RAG evaluation",
                "browser-agent": "Python browser automation tool calling evaluation",
            }
        )
        markdown = render_comparison_markdown(comparison)
        payload = json.loads(render_comparison_json(comparison))

        self.assertIn("# Job Comparison Report", markdown)
        self.assertIn("shared_skill_trends", payload)
        self.assertEqual(len(payload["job_reports"]), 2)


if __name__ == "__main__":
    unittest.main()