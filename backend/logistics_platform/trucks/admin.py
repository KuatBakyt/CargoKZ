from django.contrib import admin
from .models import Truck

@admin.register(Truck)
class TruckAdmin(admin.ModelAdmin):
    list_display = ('city', 'type', 'capacity', 'phone')
    search_fields = ('city', 'type')
    list_filter = ('city', 'type')
