from django import forms
from .models import QuoteRequest, ContactMessage

class QuoteRequestForm(forms.ModelForm):
    class Meta:
        model = QuoteRequest
        fields = ["name", "email", "phone", "origin", "destination", "package_type", "weight_kg", "details"]
        widgets = {"details": forms.Textarea(attrs={"rows": 4})}

class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 5})}
