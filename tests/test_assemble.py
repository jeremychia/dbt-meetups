"""Tests for research/assemble.py.

Run from the repo root: python3 -m unittest discover -s tests -v
"""

import os
import sys
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "research"))
sys.path.insert(0, os.path.join(REPO_ROOT, "pipeline"))
import assemble  # noqa: E402


class AddChapterSpeakersTests(unittest.TestCase):
    def test_speaker_joins_the_company_whose_id_matches_their_employer(self):
        # the talk names the employer "Synq", while the file already calls that company by a longer name
        existing = assemble.company(
            {"name": "SYNQ (acquired by Coalesce)", "id": "synq"}
        )
        companies = [existing]
        past = [
            {
                "date": "2025-03-06",
                "talks": [
                    {
                        "speaker": "Mikkel Dengsoe",
                        "company": "Synq",
                        "title": "data quality",
                    }
                ],
            }
        ]
        assemble.add_chapter_speakers(companies, past, "Berlin dbt Meetup", "Berlin")
        self.assertEqual(len(companies), 1)
        self.assertEqual([p["name"] for p in existing["people"]], ["Mikkel Dengsoe"])

    def test_a_panel_or_a_cut_short_name_is_not_a_person_and_a_freelancer_is_independent(
        self,
    ):
        companies = []
        past = [
            {
                "date": "2024-09-25",
                "talks": [
                    {
                        "speaker": "Various Analytics Engineers",
                        "company": "Panel",
                        "title": "cost",
                    },
                    {
                        "speaker": "Anya Pr...",
                        "company": None,
                        "title": "snapshots",
                    },
                    {
                        "speaker": "Louis Guitton",
                        "company": "Freelance Data Engineer",
                        "title": "alternatives",
                    },
                ],
            }
        ]
        assemble.add_chapter_speakers(companies, past, "Berlin dbt Meetup", "Berlin")
        self.assertEqual(
            [(c["name"], [p["name"] for p in c["people"]]) for c in companies],
            [("Independent / no company", ["Louis Guitton"])],
        )


if __name__ == "__main__":
    unittest.main()
