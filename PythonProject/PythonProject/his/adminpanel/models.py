from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from .managers import CaseworkerManager  # import the new manager

class Caseworker(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')])
    empno = models.CharField(max_length=10, unique=True, editable=False, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CaseworkerManager()  # custom manager assigned here

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']  # optional, can be removed if not needed

    def __str__(self):
        return self.username

    def save(self, *args, **kwargs):
        if not self.empno:
            last = Caseworker.objects.order_by('id').last()
            next_id = 1001 if not last else last.id + 1
            self.empno = f'CW{next_id}'
        super().save(*args, **kwargs)
from django.db import models

class Plan(models.Model):
    name = models.CharField(max_length=100, unique=True)
    income_limit = models.PositiveIntegerField(default=0)
    minimum_age = models.PositiveIntegerField(default=0)
    maximum_age = models.PositiveIntegerField(blank=True, null=True)
    minimum_children = models.PositiveIntegerField(default=0)  # 🆕 Add this
    eligibility = models.TextField(blank=True)

    def __str__(self):
        return self.name
