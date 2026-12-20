from django.shortcuts import render
from .models import Shipment

def tracking(request):
    shipment = None
    searched = False
    number = ""
    if request.method == "GET" and request.GET.get("number"):
        number = request.GET.get("number", "").strip()
        searched = True
        if len(number) <= 32:
            shipment = Shipment.objects.filter(tracking_number__iexact=number).first()
    events = shipment.events.filter(public_visible=True) if shipment else []
    return render(request, "shipments/tracking.html", {
        "shipment": shipment, "events": events, "searched": searched, "number": number
    })
