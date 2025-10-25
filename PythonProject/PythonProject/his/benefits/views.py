from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from adminpanel.models import Plan
from eligibility_determination.eligibility import is_eligible


class BenefitCheckAPIView(APIView):
    def post(self, request):
        data = request.data

        try:
            plan = Plan.objects.get(id=data.get("plan_id"))
        except Plan.DoesNotExist:
            return Response({"error": "Invalid plan_id"}, status=status.HTTP_404_NOT_FOUND)

        class DummyCitizen:
            income = int(data.get("income", 0))
            age = int(data.get("age", 0))
            children_count = int(data.get("children_count", 0))

        citizen = DummyCitizen()
        eligible, message = is_eligible(citizen, plan)

        amount = None
        if eligible:
            if citizen.children_count == 1:
                if 10000 <= citizen.income <= 15000:
                    amount = 100
                elif citizen.income < 10000:
                    amount = 125
                else:
                    amount = 75
            elif citizen.children_count == 2:
                if 10000 <= citizen.income <= 15000:
                    amount = 125
                elif citizen.income < 10000:
                    amount = 150
                else:
                    amount = 75
            else:
                if citizen.income > 7000:
                    amount = 75
                elif citizen.income > 5000:
                    amount = 100
                else:
                    amount = 125

        return Response({
            "eligible": eligible,
            "message": message,
            "benefit": amount
        })
