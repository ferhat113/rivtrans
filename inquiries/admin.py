from django.contrib import admin
from .models import QuoteRequest, ContactMessage

@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "origin", "destination", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("name", "email", "phone", "origin", "destination")

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "handled", "created_at")
    list_filter = ("handled", "created_at")
    search_fields = ("name", "email", "subject")
