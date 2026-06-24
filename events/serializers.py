from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Event, Registration


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "first_name", "last_name"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class EventListSerializer(serializers.ModelSerializer):
    spots_remaining = serializers.IntegerField(read_only=True)
    is_full = serializers.BooleanField(read_only=True)

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "location",
            "start_date",
            "end_date",
            "capacity",
            "spots_remaining",
            "is_full",
            "is_active",
        ]


class EventDetailSerializer(serializers.ModelSerializer):
    spots_remaining = serializers.IntegerField(read_only=True)
    is_full = serializers.BooleanField(read_only=True)
    organizer_name = serializers.CharField(source="organizer.username", read_only=True, default=None)

    class Meta:
        model = Event
        fields = [
            "id",
            "title",
            "description",
            "location",
            "start_date",
            "end_date",
            "capacity",
            "spots_remaining",
            "is_full",
            "is_active",
            "organizer_name",
            "created_at",
            "updated_at",
        ]


class RegistrationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = ["notes"]

    def validate(self, attrs):
        event = self.context["event"]
        user = self.context["request"].user

        if not event.is_active:
            raise serializers.ValidationError("This event is no longer active.")

        if event.is_full:
            raise serializers.ValidationError("This event is at full capacity.")

        existing = Registration.objects.filter(
            user=user,
            event=event,
            status=Registration.Status.REGISTERED,
        ).exists()
        if existing:
            raise serializers.ValidationError("You are already registered for this event.")

        return attrs

    def create(self, validated_data):
        return Registration.objects.create(
            user=self.context["request"].user,
            event=self.context["event"],
            **validated_data,
        )


class RegistrationSerializer(serializers.ModelSerializer):
    event = EventListSerializer(read_only=True)
    event_id = serializers.IntegerField(source="event.id", read_only=True)

    class Meta:
        model = Registration
        fields = [
            "id",
            "event_id",
            "event",
            "status",
            "notes",
            "registered_at",
            "updated_at",
        ]
        read_only_fields = ["status", "registered_at", "updated_at"]
