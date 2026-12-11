import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import match_resume, terms

class ResumePilotTests(unittest.TestCase):
    def test_match_and_gap(self):
        r = match_resume("Python developer with SQL experience", "Need Python, SQL and AWS")
        self.assertEqual(r["matched_terms"], ["python", "sql"])
        self.assertIn("aws", r["missing_terms"])

    def test_score_bounds(self):
        self.assertEqual(match_resume("", "Python SQL")["score_percent"], 0)

    def test_evidence_is_returned(self):
        r = match_resume("Built API with FastAPI", "FastAPI API")
        self.assertTrue(r["evidence"]["fastapi"])
