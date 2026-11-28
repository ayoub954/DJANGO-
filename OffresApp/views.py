from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import OffreForm
from .models import Offre


def liste_offres(request):
    offres = (
        Offre.objects
        .select_related("expedition", "transporteur", "vehicule")
        .order_by("-date_proposition")
    )
    return render(request, "offres/liste.html", {"offres": offres})


def detail_offre(request, pk):
    offre = get_object_or_404(
        Offre.objects.select_related("expedition", "transporteur", "vehicule"), pk=pk
    )
    peut_modifier = request.user.is_authenticated and request.user.peut_modifier(offre.transporteur)
    return render(request, "offres/detail.html", {"offre": offre, "peut_modifier": peut_modifier})


@login_required
@require_http_methods(["GET", "POST"])
def supprimer_offre(request, pk):
    offre = get_object_or_404(Offre.objects.select_related("expedition"), pk=pk)
    if not request.user.peut_modifier(offre.transporteur):
        raise PermissionDenied
    if request.method == "POST":
        reference = offre.expedition.reference
        offre.delete()
        messages.success(request, f"Offre sur {reference} supprimee.")
        return redirect("offres:liste")
    return render(request, "offres/confirmer_suppression.html", {"offre": offre})


@login_required
def ajouter_offre(request):
    if not (request.user.est_admin or request.user.est_transporteur):
        raise PermissionDenied
    form = OffreForm(request.POST or None, user=request.user)
    if form.is_valid():
        offre = form.save()
        messages.success(request, "Offre ajoutee.")
        return redirect("offres:detail", pk=offre.pk)
    return render(request, "offres/form.html", {"form": form})


@login_required
def modifier_offre(request, pk):
    offre = get_object_or_404(Offre, pk=pk)
    if not request.user.peut_modifier(offre.transporteur):
        raise PermissionDenied
    form = OffreForm(request.POST or None, instance=offre, user=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, "Offre modifiee.")
        return redirect("offres:detail", pk=pk)
    return render(request, "offres/form.html", {"form": form, "offre": offre})
