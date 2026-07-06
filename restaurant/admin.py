from django.contrib import admin
from .models import Table


@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ("numero", "places", "etat", "mise_a_jour")
    list_filter = ("etat",)
    search_fields = ("numero",)
