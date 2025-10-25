from django.contrib import admin
from .models import Citizen

@admin.register(Citizen)
class CitizenAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'age', 'income', 'children_count', 'plan', 'caseworker']
    search_fields = ['name', 'email', 'phone']
    list_filter = ['plan', 'caseworker']
