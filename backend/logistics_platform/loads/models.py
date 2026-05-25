from django.db import models
from django.utils import timezone
from datetime import timedelta

class Load(models.Model):
    from_city = models.CharField(max_length=100)
    to_city = models.CharField(max_length=100)
    description = models.TextField()
    weight = models.FloatField()
    volume = models.FloatField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    phone = models.CharField(max_length=20)
    whatsapp = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    type = models.CharField(max_length=50, default="Неизвестно")

    def __str__(self):
        return f"{self.from_city} → {self.to_city}"

    def deactivate_if_expired(self):
        if self.created_at < timezone.now() - timedelta(days=7):
            self.is_active = False
            self.save()
