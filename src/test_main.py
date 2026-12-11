import unittest
from unittest.mock import patch

from src.main import find_matching_candidates,get_required_skills,get_min_experience

class TestCandidateMatching(unittest.TestCase):

    def test_find_matching_candidates(self):
        test_candidates=[{"name" : "Balde", "experience": 6, "skills" : ["Java", "Python", "Spring"]},
        {"name" : "Dante", "experience": 2, "skills" : ["Testing", "Bookkeeping", "Law"]}]
        result = find_matching_candidates(candidates = test_candidates, required_skills=["Java"],
                                          min_experience=2)
        self.assertEqual(len(result), 1)

    def test_no_matching_candidate(self):
        test_candidates = [
            {"name" : "emma", "experience": 9, "skills": ["Python", "data"]},
            {"name": "Johnbull", "experience": 4, "skills": ["typing", "skating"]}
        ]
        result = find_matching_candidates(candidates= test_candidates, required_skills=["Docker"],
                                          min_experience=3)
        self.assertEqual(result, [])

    def test_not_meeting_minimum_experience(self):
        test_candidates = [
            {"name" : "emma", "experience": 9, "skills": ["Python", "data"]},
            {"name": "Johnbull", "experience": 4, "skills": ["typing", "skating"]}
        ]
        result = find_matching_candidates(candidates= test_candidates, required_skills=["Python"]
                                          ,min_experience=10)
        self.assertEqual(result,[])

    def test_meeting_experience_but_missing_required_skill(self):
        test_candidates = [
            {"name": "emma", "experience": 9, "skills": ["Python", "data"]},
            {"name": "Johnbull", "experience": 4, "skills": ["typing", "skating"]}
            ]
        result = find_matching_candidates(candidates= test_candidates, required_skills=["excel"],
                                          min_experience= 9)
        self.assertEqual(result, [])

    def test_get_required_skills_input(self):
        with patch("builtins.input",  return_value = "Java, Spring"):
            result = get_required_skills()
        self.assertEqual(result, ["Java", "Spring"])

    def test_get_required_skills_invalid_skill(self):
        with patch("builtins.input", side_effect = ["Java,,Spring", "Java,Spring"]):
            result = get_required_skills()
        self.assertEqual(result, ["Java", "Spring"])

    def test_get_min_experience_is_integer(self):
        with patch("builtins.input", return_value = "5"):
            result = get_min_experience()
        self.assertIsInstance(result, int)
        self.assertEqual(result, 5)

    def test_get_min_experience_invalid_input(self):
        with patch("builtins.input", side_effect = ["abc", "-3", "5"]):
            result = get_min_experience()
        self.assertIsInstance(result, int)
        self.assertEqual(result, 5)
