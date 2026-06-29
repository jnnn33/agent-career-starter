import json
import unittest

from agent_career_starter.planner import build_report, render_json, render_markdown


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


if __name__ == "__main__":
    unittest.main()
