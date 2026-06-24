from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta

from events.models import Event


class Command(BaseCommand):
    help = "Load sample events for development"

    def handle(self, *args, **options):
        admin_user, created = User.objects.get_or_create(
            username="admin",
            defaults={
                "email": "admin@example.com",
                "is_staff": True,
                "is_superuser": True,
            },
        )
        if created:
            admin_user.set_password("admin123")
            admin_user.save()
            self.stdout.write(self.style.SUCCESS("Created admin user (admin / admin123)"))

        now = timezone.now()
        samples = [
            {
                "title": "Python Workshop",
                "description": "Hands-on Python fundamentals for beginners.",
                "location": "Room 101, Tech Center",
                "start_date": now + timedelta(days=7),
                "end_date": now + timedelta(days=7, hours=3),
                "capacity": 30,
            },
            {
                "title": "Web Dev Meetup",
                "description": "Monthly meetup covering modern web frameworks.",
                "location": "Downtown Hub",
                "start_date": now + timedelta(days=14),
                "end_date": now + timedelta(days=14, hours=2),
                "capacity": 50,
            },
            {
                "title": "Data Science Summit",
                "description": "Talks on ML, analytics, and data engineering.",
                "location": "Convention Hall B",
                "start_date": now + timedelta(days=30),
                "end_date": now + timedelta(days=31),
                "capacity": 200,
            },
        ]

        for data in samples:
            event, created = Event.objects.get_or_create(
                title=data["title"],
                defaults={**data, "organizer": admin_user},
            )
            if created:
                self.stdout.write(f"  Created event: {event.title}")

        self.stdout.write(self.style.SUCCESS("Sample data loaded."))
