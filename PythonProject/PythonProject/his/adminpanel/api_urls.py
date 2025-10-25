from django.urls import path
from .views import CaseworkerRegister, CaseworkerLogin

urlpatterns = [
    path('register/', CaseworkerRegister.as_view(), name='caseworker-register'),
    path('login/', CaseworkerLogin.as_view(), name='caseworker-login'),
]
