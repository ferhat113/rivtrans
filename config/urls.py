from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("website.urls")),
    path("colis/", include("shipments.urls")),
    path("demandes/", include("inquiries.urls")),
]
