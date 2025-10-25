from django.urls import path
from .views import BenefitCheckAPIView

urlpatterns = [
    path('check/', BenefitCheckAPIView.as_view(), name='benefit-check'),
]
