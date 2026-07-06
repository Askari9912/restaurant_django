"""Routes de l'application restaurant."""
from django.urls import path

from . import views

urlpatterns = [
    path("", views.liste_tables, name="liste_tables"),
    path("tables/<int:table_id>/", views.detail_table, name="detail_table"),
    path(
        "tables/<int:table_id>/action/<str:action>/",
        views.changer_etat,
        name="changer_etat",
    ),
]
