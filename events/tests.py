from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from .models import Event, Registration


class EventRegistrationAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username="jane", password="securepass123")
        self.event = Event.objects.create(
            title="Test Event",
            description="A test event",
            location="Test Hall",
            start_date=timezone.now() + timedelta(days=1),
            end_date=timezone.now() + timedelta(days=1, hours=2),
            capacity=2,
        )

    def test_list_events(self):
        response = self.client.get("/api/events/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_event_detail(self):
        response = self.client.get(f"/api/events/{self.event.pk}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Test Event")

    def test_register_and_cancel(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.post(
            f"/api/events/{self.event.pk}/register/",
            {"notes": "Hello"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], Registration.Status.REGISTERED)

        reg_id = response.data["id"]
        response = self.client.get("/api/registrations/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

        response = self.client.post(f"/api/registrations/{reg_id}/cancel/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], Registration.Status.CANCELLED)

    def test_duplicate_registration_rejected(self):
        self.client.force_authenticate(user=self.user)
        self.client.post(f"/api/events/{self.event.pk}/register/", {}, format="json")
        response = self.client.post(f"/api/events/{self.event.pk}/register/", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_capacity_enforced(self):
        other = User.objects.create_user(username="bob", password="securepass123")
        self.client.force_authenticate(user=self.user)
        self.client.post(f"/api/events/{self.event.pk}/register/", {}, format="json")
        self.client.force_authenticate(user=other)
        self.client.post(f"/api/events/{self.event.pk}/register/", {}, format="json")

        third = User.objects.create_user(username="carol", password="securepass123")
        self.client.force_authenticate(user=third)
        response = self.client.post(f"/api/events/{self.event.pk}/register/", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
