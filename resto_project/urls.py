"""URLs principales du projet."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Toutes les URLs de l'app restaurant démarrent à la racine
    path("", include("restaurant.urls")),
]
