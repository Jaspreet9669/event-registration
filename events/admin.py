from django.contrib import admin

from .models import Event, Registration


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ["title", "location", "start_date", "capacity", "is_active", "organizer"]
    list_filter = ["is_active", "start_date"]
    search_fields = ["title", "location", "description"]
    date_hierarchy = "start_date"
    raw_id_fields = ["organizer"]


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ["user", "event", "status", "registered_at"]
    list_filter = ["status", "registered_at"]
    search_fields = ["user__username", "user__email", "event__title"]
    raw_id_fields = ["user", "event"]
