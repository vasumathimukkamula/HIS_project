from django.urls import path
from .views import CheckEligibilityAPIView

urlpatterns = [
    path('check/', CheckEligibilityAPIView.as_view(), name='check-eligibility'),
]
