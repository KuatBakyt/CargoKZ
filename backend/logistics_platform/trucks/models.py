from django.db import models
from django.utils import timezone
from datetime import timedelta

class Truck(models.Model):
    city = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    capacity = models.FloatField()
    description = models.TextField()
    phone = models.CharField(max_length=20)
    whatsapp = models.CharField(max_length=20, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type} ({self.capacity} т) в {self.city}"

    def deactivate_if_expired(self):
        if self.created_at < timezone.now() - timedelta(days=7):
            self.is_active = False
            self.save()