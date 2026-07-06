# Projet Restaurant – Django (niveau débutant)

Petit projet Django illustrant le **cycle de vie d'une table** dans un restaurant.

> Django suit le pattern **MVT** (Model – View – Template), qui est l'équivalent Django du **MVC** classique :
>
> | MVC classique   | Django (MVT)              |
> |-----------------|---------------------------|
> | Model           | Model (`models.py`)       |
> | View (UI)       | Template (`.html`)        |
> | Controller      | View (`views.py`)         |

## Les 5 états d'une table

1. 🟢 **Libre (Available)** : prête à être réservée ou attribuée.
2. 🟡 **Réservée (Reserved)** : bloquée pour un futur client.
3. 🔴 **Occupée (Occupied)** : les clients sont assis et mangent.
4. 🧹 **À nettoyer (Dirty)** : les clients sont partis, la table doit être nettoyée.
5. ⚫ **Hors service (Out of Order)** : en maintenance ou cassée.

## Installation

```bash
python -m venv venv
source venv/bin/activate           # (Windows : venv\Scripts\activate)
pip install "django>=5.0"

# Créer la base et un compte admin
python manage.py makemigrations restaurant
python manage.py migrate
python manage.py createsuperuser

# Lancer le serveur
python manage.py runserver
```

Ouvrir http://127.0.0.1:8000/ pour voir les tables,
et http://127.0.0.1:8000/admin/ pour l'administration.

## Structure

```
restaurant_django/
├── manage.py
├── resto_project/          # Configuration du projet
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── restaurant/             # Application "restaurant"
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py           # M (Model)
    ├── views.py            # C (Controller côté MVC)
    ├── urls.py
    └── templates/
        └── restaurant/
            ├── base.html
            ├── table_list.html   # V (View / Template)
            └── table_detail.html
```
