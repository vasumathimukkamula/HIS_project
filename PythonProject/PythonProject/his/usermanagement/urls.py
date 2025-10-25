from django.urls import path
from .views import CitizenCreateView,CitizenListView

urlpatterns = [
    path('citizen/create/', CitizenCreateView.as_view(), name='citizen-create'),
    path('citizenslist/', CitizenListView.as_view(), name='citizen-list'),
]
