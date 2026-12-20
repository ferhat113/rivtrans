from django.db import models

class QuoteRequest(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Nouvelle"
        PROCESSING = "processing", "En cours"
        SENT = "sent", "Devis envoyé"
        ACCEPTED = "accepted", "Acceptée"
        DECLINED = "declined", "Refusée"
        CLOSED = "closed", "Terminée"

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    origin = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    package_type = models.CharField(max_length=80)
    weight_kg = models.DecimalField(max_digits=7, decimal_places=2, null=True, blank=True)
    details = models.TextField(blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Devis — {self.name} ({self.created_at:%Y-%m-%d})"

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    handled = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
