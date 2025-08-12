from django.shortcuts import render, redirect
from .forms import MedicamentForm, VenteForm, CommandeForm
from .forms import CategorieForm
from .models import Medicament  
from .models import Vente, Commande


def home(request):
    return render(request, 'pharmacie/home.html')


def ajouter_medicament(request):
    form = MedicamentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'pharmacie/ajouter_medicament.html', {'form': form})

def enregistrer_vente(request):
    form = VenteForm(request.POST or None)
    if form.is_valid():
        vente = form.save(commit=False)
        vente.vendeur = request.user
        vente.save()
        return redirect('home')
    return render(request, 'pharmacie/enregistrer_vente.html', {'form': form})

def passer_commande(request):
    form = CommandeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'pharmacie/passer_commande.html', {'form': form})

def ajouter_categorie(request):
    form = CategorieForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'pharmacie/ajouter_categorie.html', {'form': form})


def liste_medicaments(request):
    medicaments = Medicament.objects.all()
    return render(request, 'pharmacie/liste_medicaments.html', {'medicaments': medicaments})

def liste_ventes(request):
    ventes = Vente.objects.select_related('medicament', 'vendeur').order_by('-date_vente')
    return render(request, 'pharmacie/liste_ventes.html', {'ventes': ventes})

def liste_commandes(request):
    commandes = Commande.objects.select_related('medicament', 'fournisseur').order_by('-date_commande')
    return render(request, 'pharmacie/liste_commandes.html', {'commandes': commandes})




