from rest_framework import serializers
from usermanagement.models import Citizen
from eligibility_determination.eligibility import is_eligible

class CitizenSerializer(serializers.ModelSerializer):
    class Meta:
        model = Citizen
        fields = '__all__'

    def validate(self, data):
        plan = data.get('plan')
        # Create temporary object to simulate citizen
        citizen = type("FakeCitizen", (), data)

        eligible, reason = is_eligible(citizen, plan)
        if not eligible:
            raise serializers.ValidationError({"plan": reason})
        return data
