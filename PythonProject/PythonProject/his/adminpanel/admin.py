from django.contrib import admin
from .models import Caseworker, Plan

@admin.register(Caseworker)
class CaseworkerAdmin(admin.ModelAdmin):
    list_display = ['username', 'name', 'email', 'empno', 'is_active']
    search_fields = ['username', 'empno']

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'income_limit',
        'minimum_age',
        'maximum_age',
        'minimum_children',
    ]
    search_fields = ['name']
    list_filter = ['income_limit', 'minimum_age', 'maximum_age', 'minimum_children']