from django import forms
from .models import Medicament, Vente, Commande
from .models import Categorie

class MedicamentForm(forms.ModelForm):
    class Meta:
        model = Medicament
        fields = ['nom', 'categorie', 'fournisseur', 'prix_unitaire', 'quantite_en_stock', 'date_expiration']

class VenteForm(forms.ModelForm):
    class Meta:
        model = Vente
        fields = ['medicament', 'quantite']

class CommandeForm(forms.ModelForm):
    class Meta:
        model = Commande
        fields = ['medicament', 'fournisseur', 'quantite']

class CategorieForm(forms.ModelForm):
    class Meta:
        model = Categorie
        fields = ['nom']

