from django.contrib import admin
from .models import Benefit

@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
    list_display = ['citizen', 'amount',]
    search_fields = ['citizen__name', 'citizen__email']
