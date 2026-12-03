
import unittest

from scoring import calculate_lead_score


class TestLeadScoring(unittest.TestCase):

    TARGET_ROLES = [
        "Head of Sales",
        "Sales Director",
        "VP Sales",
        "Business Development"
    ]

    TARGET_INDUSTRIES = [
        "SaaS",
        "IT Services",
        "FinTech",
        "Software"
    ]

    def calculate(self, role, industry, size, context):
        return calculate_lead_score(
            role=role,
            industry=industry,
            company_size=size,
            prospect_context=context,
            product="AI-powered sales automation software",
            target_roles=self.TARGET_ROLES,
            target_industries=self.TARGET_INDUSTRIES,
            min_size=50,
            max_size=1000
        )

    def test_high_priority_sales_prospect(self):
        score, priority, breakdown = self.calculate(
            "Head of Sales",
            "SaaS",
            500,
            "Improving sales automation and prospect management"
        )

        self.assertEqual(priority, "High")
        self.assertGreaterEqual(score, 80)

    def test_hr_prospect_low_priority(self):
        score, priority, breakdown = self.calculate(
            "HR Manager",
            "Manufacturing",
            80,
            "Managing employee operations"
        )

        self.assertEqual(priority, "Low")
        self.assertEqual(breakdown["Role Relevance"], 0)
        self.assertEqual(breakdown["Industry Relevance"], 0)

    def test_student_prospect_low_priority(self):
        score, priority, breakdown = self.calculate(
            "Student",
            "Education",
            10,
            "Learning about education technology"
        )

        self.assertEqual(priority, "Low")

    def test_company_size_within_icp(self):
        score, priority, breakdown = self.calculate(
            "Head of Sales",
            "SaaS",
            500,
            "Sales automation software"
        )

        self.assertEqual(
            breakdown["Company Size Fit"], 20
        )

    def test_company_size_outside_icp(self):
        score, priority, breakdown = self.calculate(
            "Head of Sales",
            "SaaS",
            1500,
            "Sales automation software"
        )

        self.assertEqual(
            breakdown["Company Size Fit"], 10
        )

    def test_score_never_exceeds_100(self):
        score, priority, breakdown = self.calculate(
            "Head of Sales",
            "SaaS",
            500,
            "AI sales automation software prospect management"
        )

        self.assertLessEqual(score, 100)
        self.assertGreaterEqual(score, 0)

    def test_breakdown_totals_match_score(self):
        score, priority, breakdown = self.calculate(
            "Head of Sales",
            "SaaS",
            500,
            "AI-powered sales automation software"
        )

        self.assertEqual(sum(breakdown.values()), score)


if __name__ == "__main__":
    unittest.main(verbosity=2)
