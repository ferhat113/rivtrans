from django.urls import path
from .views import tracking

app_name = "shipments"
urlpatterns = [path("suivi/", tracking, name="tracking")]
