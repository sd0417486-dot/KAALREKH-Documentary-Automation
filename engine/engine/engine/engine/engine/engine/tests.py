import unittest

from engine.brief import generate_brief
from engine.quality import check_project
from engine.workflow import get_workflow, update_stage


class KaalrekhTests(unittest.TestCase):

    def test_brief_generation(self):
        brief = generate_brief("सिंधु घाटी सभ्यता के रहस्य")
        self.assertIn("सिंधु घाटी सभ्यता के रहस्य", brief)
        self.assertIn("LANGUAGE: Hindi", brief)

    def test_quality_check(self):
        brief = generate_brief("सिंधु घाटी सभ्यता के रहस्य")
        result = check_project("सिंधु घाटी सभ्यता के रहस्य", brief)
        self.assertTrue(result["passed"])

    def test_workflow(self):
        workflow = get_workflow()
        update_stage(workflow, "Research", "Completed")
        self.assertEqual(workflow[0]["status"], "Completed")

    def test_empty_topic(self):
        with self.assertRaises(ValueError):
            generate_brief("")


if __name__ == "__main__":
    unittest.main()
