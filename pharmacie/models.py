from django.db import models
from django.contrib.auth.models import User

class Categorie(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom

class Fournisseur(models.Model):
    nom = models.CharField(max_length=100)
    contact = models.CharField(max_length=100, blank=True)
    adresse = models.TextField(blank=True)

    def __str__(self):
        return self.nom

class Medicament(models.Model):
    nom = models.CharField(max_length=200)
    categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True)
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.SET_NULL, null=True)
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)
    quantite_en_stock = models.PositiveIntegerField()
    date_expiration = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.nom

class Vente(models.Model):
    medicament = models.ForeignKey(Medicament, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()
    date_vente = models.DateTimeField(auto_now_add=True)
    vendeur = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    def total(self):
        return self.quantite * self.medicament.prix_unitaire

    def __str__(self):
        return f"{self.quantite} x {self.medicament.nom} ({self.date_vente.date()})"

class Commande(models.Model):
    medicament = models.ForeignKey(Medicament, on_delete=models.CASCADE)
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.SET_NULL, null=True)
    quantite = models.PositiveIntegerField()
    date_commande = models.DateField(auto_now_add=True)
    receptionnee = models.BooleanField(default=False)

    def __str__(self):
        return f"Commande de {self.quantite} x {self.medicament.nom}"
