from django.core.management.base import BaseCommand
from loads.models import Load
from django.utils import timezone
from datetime import timedelta

class Command(BaseCommand):
    help = "Deactivate expired loads"

    def handle(self, *args, **kwargs):
        expired = Load.objects.filter(
            created_at__lt=timezone.now() - timedelta(days=7),
            is_active=True
        )
        for load in expired:
            load.is_active = False
            load.save()
        self.stdout.write(self.style.SUCCESS(f"Deactivated {expired.count()} loads"))
