from django.db import models
from django.db import models
from adminpanel.models import Caseworker, Plan

class Citizen(models.Model):
    caseworker = models.ForeignKey(Caseworker, on_delete=models.CASCADE)
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)
    age = models.PositiveIntegerField(default=0)
    income = models.PositiveIntegerField(default=0)
    children_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name


from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView
from .models import Citizen
from .serializers import CitizenSerializer

class CitizenListView(ListAPIView):
    serializer_class = CitizenSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Citizen.objects.filter(caseworker=self.request.user)
