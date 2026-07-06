"""
MODEL (le "M" de MVC / MVT)
---------------------------
Décrit les données : une Table de restaurant a un numéro, un nombre
de places et un état parmi 5 valeurs possibles.
"""
from django.db import models


class Table(models.Model):
    # Les 5 états possibles d'une table (cycle de vie)
    LIBRE = "LIBRE"
    RESERVEE = "RESERVEE"
    OCCUPEE = "OCCUPEE"
    A_NETTOYER = "A_NETTOYER"
    HORS_SERVICE = "HORS_SERVICE"

    ETATS = [
        (LIBRE, "🟢 Libre"),
        (RESERVEE, "🟡 Réservée"),
        (OCCUPEE, "🔴 Occupée"),
        (A_NETTOYER, "🧹 À nettoyer"),
        (HORS_SERVICE, "⚫ Hors service"),
    ]

    numero = models.PositiveIntegerField(unique=True, verbose_name="Numéro")
    places = models.PositiveIntegerField(default=2, verbose_name="Nombre de places")
    etat = models.CharField(
        max_length=20,
        choices=ETATS,
        default=LIBRE,
    )
    mise_a_jour = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["numero"]
        verbose_name = "Table"
        verbose_name_plural = "Tables"

    def __str__(self):
        return f"Table {self.numero} ({self.get_etat_display()})"

    # --- Petites méthodes "métier" (transitions du cycle de vie) ---
    def reserver(self):
        self.etat = self.RESERVEE
        self.save()

    def occuper(self):
        self.etat = self.OCCUPEE
        self.save()

    def liberer_a_nettoyer(self):
        self.etat = self.A_NETTOYER
        self.save()

    def nettoyer(self):
        self.etat = self.LIBRE
        self.save()

    def mettre_hors_service(self):
        self.etat = self.HORS_SERVICE
        self.save()
