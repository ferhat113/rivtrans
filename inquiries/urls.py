from django.urls import path
from . import views

app_name = "inquiries"
urlpatterns = [
    path("devis/", views.quote, name="quote"),
    path("contact/", views.contact, name="contact"),
]
