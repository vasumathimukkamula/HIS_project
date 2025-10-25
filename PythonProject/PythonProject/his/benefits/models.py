from django.db import models

# Create your models here.

from django.db import models
from usermanagement.models import Citizen
from adminpanel.models import Plan

from django.db import models
from usermanagement.models import Citizen

class Benefit(models.Model):
    citizen = models.OneToOneField(Citizen, on_delete=models.CASCADE, related_name='benefit')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    #created_at = models.DateTimeField(auto_now_add=True)  # ✅ required

    def __str__(self):
        return f"{self.citizen.name} - ${self.amount}"