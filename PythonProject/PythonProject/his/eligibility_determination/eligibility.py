from adminpanel.models import Plan
from usermanagement.models import Citizen

def is_eligible(citizen: Citizen, plan: Plan) -> tuple[bool, str]:
    """
    Checks if a citizen is eligible for a given plan.
    """

    # Income check (only if a positive limit is actually set)
    if plan.income_limit:
        if citizen.income > plan.income_limit:
            return False, f"Not eligible for {plan.name}: income must be ≤ ${plan.income_limit}, but yours is ${citizen.income}."

    # Minimum age
    if plan.minimum_age:
        if citizen.age < plan.minimum_age:
            return False, f"Not eligible for {plan.name}: must be at least {plan.minimum_age} years old, but you're {citizen.age}."

    # Maximum age
    if plan.maximum_age:
        if citizen.age > plan.maximum_age:
            return False, f"Not eligible for {plan.name}: must be under {plan.maximum_age + 1}, but you're {citizen.age}."

    # Minimum children
    if plan.minimum_children:
        if citizen.children_count < plan.minimum_children:
            return False, f"Not eligible for {plan.name}: requires at least {plan.minimum_children} children, but you have {citizen.children_count}."

    return True, f"✅ Eligible for {plan.name}."
