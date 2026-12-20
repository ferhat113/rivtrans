from django.db import models
from django.utils import timezone

class Shipment(models.Model):
    class Status(models.TextChoices):
        REGISTERED = "registered", "Colis enregistré"
        COLLECTED = "collected", "Colis récupéré"
        IN_TRANSIT = "in_transit", "En cours d'acheminement"
        OUT_FOR_DELIVERY = "out_for_delivery", "En cours de livraison"
        DELIVERED = "delivered", "Livré"
        DELIVERY_FAILED = "delivery_failed", "Livraison échouée"
        CANCELLED = "cancelled", "Annulé"
        RETURNED = "returned", "Retourné à l'expéditeur"

    tracking_number = models.CharField(max_length=32, unique=True, db_index=True)
    origin = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    status = models.CharField(max_length=24, choices=Status.choices, default=Status.REGISTERED)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.tracking_number

class TrackingEvent(models.Model):
    shipment = models.ForeignKey(Shipment, on_delete=models.PROTECT, related_name="events")
    status = models.CharField(max_length=24, choices=Shipment.Status.choices)
    location = models.CharField(max_length=120, blank=True)
    description = models.CharField(max_length=240, blank=True)
    occurred_at = models.DateTimeField(default=timezone.now)
    public_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["-occurred_at"]

    def __str__(self):
        return f"{self.shipment.tracking_number} — {self.get_status_display()}"
