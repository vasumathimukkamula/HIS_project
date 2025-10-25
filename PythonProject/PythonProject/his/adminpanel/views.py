from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .serializers import CaseworkerSerializer

class CaseworkerRegister(APIView):
    def post(self, request):
        serializer = CaseworkerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Caseworker registered successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CaseworkerLogin(TokenObtainPairView):
    serializer_class = TokenObtainPairSerializer


from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from .models import Caseworker, Plan

@staff_member_required
def admin_dashboard(request):
    total_caseworkers = Caseworker.objects.count()
    total_plans = Plan.objects.count()

    context = {
        'total_caseworkers': total_caseworkers,
        'total_plans': total_plans,
    }
    return render(request, 'adminpanel/dashboard.html', context)
