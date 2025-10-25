from rest_framework import serializers
from .models import Citizen


class CitizenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Citizen
        fields = ['id', 'name', 'email', 'phone', 'age', 'income', 'children_count', 'plan']

    def validate(self, data):
        age = data.get('age')
        income = data.get('income')
        children_count = data.get('children_count')
        plan = data.get('plan')

        if plan.name == "SNAP":
            if not (0 <= income <= 10000):
                raise serializers.ValidationError("SNAP eligibility: Income must be between 0 and 10,000.")

        elif plan.name == "CCAP":
            if income < 15000:
                raise serializers.ValidationError("CCAP eligibility: Income must be at least 15,000.")
            if children_count < 1:
                raise serializers.ValidationError("CCAP eligibility: Must have at least 1 child.")

        elif plan.name == "MEDICAID":
            if not (45 < age < 65):
                raise serializers.ValidationError("MEDICAID eligibility: Age must be between 45 and 65.")

        elif plan.name == "MEDICARE":
            if age < 65:
                raise serializers.ValidationError("MEDICARE eligibility: Must be age 65 or older.")

        return data
