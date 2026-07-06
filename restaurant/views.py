"""
VIEWS (le "C" de MVC — Contrôleur)
----------------------------------
Dans Django, un "view" est une fonction qui reçoit une requête HTTP,
utilise les Models, puis renvoie une réponse (souvent un Template rendu).
"""
from django.shortcuts import get_object_or_404, redirect, render

from .models import Table


def liste_tables(request):
    """Page d'accueil : affiche toutes les tables."""
    tables = Table.objects.all()
    return render(
        request,
        "restaurant/table_list.html",
        {"tables": tables},
    )


def detail_table(request, table_id):
    """Détail d'une table."""
    table = get_object_or_404(Table, pk=table_id)
    return render(
        request,
        "restaurant/table_detail.html",
        {"table": table},
    )


def changer_etat(request, table_id, action):
    """
    Change l'état d'une table selon l'action demandée.
    Exemples d'URL :
      /tables/1/action/reserver/
      /tables/1/action/occuper/
    """
    table = get_object_or_404(Table, pk=table_id)

    actions = {
        "reserver": table.reserver,
        "occuper": table.occuper,
        "liberer": table.liberer_a_nettoyer,
        "nettoyer": table.nettoyer,
        "hors_service": table.mettre_hors_service,
    }

    if action in actions:
        actions[action]()

    return redirect("detail_table", table_id=table.id)
