from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import QuoteRequestForm, ContactMessageForm

def quote(request):
    form = QuoteRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Votre demande a bien été enregistrée. Nous vous recontacterons.")
        return redirect("inquiries:quote")
    return render(request, "inquiries/quote.html", {"form": form})

def contact(request):
    form = ContactMessageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Votre message a bien été envoyé.")
        return redirect("inquiries:contact")
    return render(request, "inquiries/contact.html", {"form": form})
