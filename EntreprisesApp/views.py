from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EntrepriseForm, InscriptionForm, ProfilForm
from .models import Entreprise


def liste_entreprises(request):
    entreprises = Entreprise.objects.select_related("gerant").order_by("raison_sociale")
    return render(request, "entreprises/liste.html", {"entreprises": entreprises})


def detail_entreprise(request, pk):
    entreprise = get_object_or_404(Entreprise.objects.select_related("gerant"), pk=pk)
    context = {
        "entreprise": entreprise,
        "vehicules": entreprise.vehicules.order_by("immatriculation"),
        "expeditions": entreprise.expedition.order_by("-created_at"),
        "offres": entreprise.offres.select_related("expedition").order_by("-date_proposition"),
        "peut_modifier": request.user.is_authenticated and request.user.peut_modifier(entreprise),
    }
    return render(request, "entreprises/detail.html", context)


@login_required
def ajouter_entreprise(request):
    if not request.user.est_admin and request.user.a_une_entreprise:
        raise PermissionDenied
    form = EntrepriseForm(request.POST or None, user=request.user)
    if not request.user.est_admin:
        form.instance.gerant = request.user
    if form.is_valid():
        entreprise = form.save()
        messages.success(request, "Entreprise ajoutee.")
        return redirect("entreprises:detail", pk=entreprise.pk)
    return render(request, "entreprises/form.html", {"form": form})


@login_required
def modifier_entreprise(request, pk):
    entreprise = get_object_or_404(Entreprise, pk=pk)
    if not request.user.peut_modifier(entreprise):
        raise PermissionDenied
    form = EntrepriseForm(request.POST or None, instance=entreprise, user=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, "Entreprise modifiee.")
        return redirect("entreprises:detail", pk=pk)
    return render(request, "entreprises/form.html", {"form": form, "entreprise": entreprise})


@login_required
def supprimer_entreprise(request, pk):
    entreprise = get_object_or_404(Entreprise, pk=pk)
    if not request.user.peut_modifier(entreprise):
        raise PermissionDenied
    if request.method == "POST":
        entreprise.delete()
        messages.success(request, "Entreprise supprimee.")
        return redirect("entreprises:liste")
    return render(request, "entreprises/confirmer_suppression.html", {"entreprise": entreprise})


def inscriptionView (request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect ('Login')

    else:
        form = InscriptionForm()
    return render(request, 'inscription.html', {'form': form})


@login_required
def profil(request):
    form = ProfilForm(request.POST or None, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, "Profil mis a jour.")
        return redirect("profil")
    return render(request, "profil.html", {"form": form})
