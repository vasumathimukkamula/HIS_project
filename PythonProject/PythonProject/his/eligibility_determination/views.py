from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from adminpanel.models import Plan
from eligibility_determination.eligibility import is_eligible

class CheckEligibilityAPIView(APIView):
    def post(self, request):
        try:
            plan = Plan.objects.get(id=request.data.get("plan_id"))
        except Plan.DoesNotExist:
            return Response({"error": "Plan not found"}, status=404)

        class TempCitizen:
            income = request.data.get("income", 0)
            age = request.data.get("age", 0)
            children_count = request.data.get("children_count", 0)

        eligible, message = is_eligible(TempCitizen(), plan)
        return Response({"eligible": eligible, "message": message}, status=200)
