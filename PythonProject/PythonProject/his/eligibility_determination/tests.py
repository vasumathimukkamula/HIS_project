from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from adminpanel.models import Plan
from eligibility_determination.eligibility import is_eligible

class EligibilityTests(TestCase):
    def setUp(self):
        self.snap = Plan.objects.create(
            name="SNAP",
            income_limit=10000,
            minimum_age=0,
            maximum_age=None,
            minimum_children=0
        )

    def test_income_too_high(self):
        class DummyCitizen:
            income = 12000
            age = 30
            children_count = 0

        eligible, reason = is_eligible(DummyCitizen(), self.snap)
        self.assertFalse(eligible)
        self.assertIn("income", reason)

    def test_eligible(self):
        class DummyCitizen:
            income = 8000
            age = 25
            children_count = 0

        eligible, reason = is_eligible(DummyCitizen(), self.snap)
        self.assertTrue(eligible)
