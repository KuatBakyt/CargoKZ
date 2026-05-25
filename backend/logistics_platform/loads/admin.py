from django.contrib import admin
from .models import Load

@admin.register(Load)
class LoadAdmin(admin.ModelAdmin):
    list_display = ('from_city', 'to_city', 'price', 'is_active')
    list_filter = ('is_active', 'from_city', 'to_city')