from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('ajouter-medicament/', views.ajouter_medicament, name='ajouter_medicament'),
    path('enregistrer-vente/', views.enregistrer_vente, name='enregistrer_vente'),
    path('passer-commande/', views.passer_commande, name='passer_commande'),
    path('ajouter-categorie/', views.ajouter_categorie, name='ajouter_categorie'),
    path('medicaments/', views.liste_medicaments, name='liste_medicaments'),
    path('ventes/', views.liste_ventes, name='liste_ventes'),
    path('commandes/', views.liste_commandes, name='liste_commandes'),


]

