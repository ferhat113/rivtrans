from django.contrib import admin
from .models import Shipment, TrackingEvent

class TrackingEventInline(admin.TabularInline):
    model = TrackingEvent
    extra = 0
    ordering = ("-occurred_at",)

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ("tracking_number", "origin", "destination", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("tracking_number", "origin", "destination")
    inlines = [TrackingEventInline]

@admin.register(TrackingEvent)
class TrackingEventAdmin(admin.ModelAdmin):
    list_display = ("shipment", "status", "location", "occurred_at", "public_visible")
    list_filter = ("status", "public_visible")
    search_fields = ("shipment__tracking_number", "location")
