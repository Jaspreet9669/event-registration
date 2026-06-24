from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Event, Registration
from .serializers import (
    EventDetailSerializer,
    EventListSerializer,
    RegistrationCreateSerializer,
    RegistrationSerializer,
    UserRegistrationSerializer,
)


class RegisterUserView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]


class EventListView(generics.ListAPIView):
    queryset = Event.objects.filter(is_active=True)
    serializer_class = EventListSerializer
    permission_classes = [permissions.AllowAny]


class EventDetailView(generics.RetrieveAPIView):
    queryset = Event.objects.filter(is_active=True)
    serializer_class = EventDetailSerializer
    permission_classes = [permissions.AllowAny]


class EventRegisterView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        event = get_object_or_404(Event, pk=pk, is_active=True)
        serializer = RegistrationCreateSerializer(
            data=request.data,
            context={"request": request, "event": event},
        )
        serializer.is_valid(raise_exception=True)
        registration = serializer.save()
        return Response(
            RegistrationSerializer(registration).data,
            status=status.HTTP_201_CREATED,
        )


class RegistrationListView(generics.ListAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user).select_related("event")


class RegistrationDetailView(generics.RetrieveAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user).select_related("event")


class RegistrationCancelView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        registration = get_object_or_404(
            Registration,
            pk=pk,
            user=request.user,
        )
        if registration.status == Registration.Status.CANCELLED:
            return Response(
                {"detail": "Registration is already cancelled."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        registration.status = Registration.Status.CANCELLED
        registration.save(update_fields=["status", "updated_at"])
        return Response(RegistrationSerializer(registration).data)
