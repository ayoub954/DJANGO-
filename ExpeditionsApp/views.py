from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ExpeditionForm
from .models import Expedition


def home(request):
    return render(request, "expeditions/home.html")


def welcome(request, name):
    return HttpResponse(f"Bienvenue {name} !")


def list_expeditions(request):
    expeditions = (
        Expedition.objects
        .filter(statut="publiee")
        .select_related("entreprise")
        .order_by("-created_at")
    )
    return render(request, "expeditions/liste.html", {"expeditions": expeditions})


def expedition_detail(request, pk):
    expedition = get_object_or_404(
        Expedition.objects.select_related("entreprise"), pk=pk
    )
    offres = (
        expedition.offres
        .select_related("transporteur", "vehicule")
        .order_by("-date_proposition")
    )
    peut_modifier = request.user.is_authenticated and request.user.peut_modifier(expedition.entreprise)
    return render(
        request,
        "expeditions/detail.html",
        {"expedition": expedition, "offres": offres, "peut_modifier": peut_modifier},
    )


@login_required
@require_http_methods(["GET", "POST"])
def expedition_delete(request, pk):
    expedition = get_object_or_404(Expedition, pk=pk)
    if not request.user.peut_modifier(expedition.entreprise):
        raise PermissionDenied
    if request.method == "POST":
        reference = expedition.reference
        expedition.delete()
        messages.success(request, f"Expedition {reference} supprimee.")
        return redirect("list")
    return render(request, "expeditions/confirmer_suppression.html", {"expedition": expedition})


class Expedition_list(ListView):
    model = Expedition
    template_name = "expeditions/liste.html"
    context_object_name = "expeditions"
    extra_context = {"titre": "Toutes les expéditions"}

    def get_queryset(self):
        return (
            Expedition.objects
            .select_related("entreprise")
            .order_by("-created_at")
        )


class ExpeditionDetailView(DetailView):
    model = Expedition
    template_name = "expeditions/detail.html"
    context_object_name = "expedition"

    def get_queryset(self):
        return Expedition.objects.select_related("entreprise")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context["peut_modifier"] = user.is_authenticated and user.peut_modifier(self.object.entreprise)
        return context


class ExpeditionDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Expedition
    template_name = "expeditions/confirmer_suppression.html"
    context_object_name = "expedition"
    success_url = reverse_lazy("expedition_list")

    def test_func(self):
        return self.request.user.peut_modifier(self.get_object().entreprise)

    def form_valid(self, form):
        reference = self.object.reference
        response = super().form_valid(form)
        messages.success(self.request, f"Expedition {reference} supprimee.")
        return response


class ExpeditionCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = "expeditions/expedition_form.html"
    success_url = reverse_lazy("expedition_list")

    def test_func(self):
        return self.request.user.est_admin or self.request.user.est_chargeur

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"Expedition {self.object.reference} creee avec succes.")
        return response


class ExpeditionUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Expedition
    form_class = ExpeditionForm
    template_name = "expeditions/expedition_form.html"
    context_object_name = "expedition"
    success_url = reverse_lazy("expedition_list")

    def test_func(self):
        return self.request.user.peut_modifier(self.get_object().entreprise)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f"Expedition {self.object.reference} modifiee avec succes.")
        return response
