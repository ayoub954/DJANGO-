from django import forms

from EntreprisesApp.models import Entreprise
from VehiculesApp.models import Vehicule

from .models import Offre


class OffreForm(forms.ModelForm):
    class Meta:
        model = Offre
        fields = ["expedition", "transporteur", "vehicule", "prix", "delai_jours", "statut"]

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        if not user.est_admin:
            self.fields["transporteur"].queryset = Entreprise.objects.filter(
                gerant=user, type_entreprise="transporteur"
            )
            self.fields["vehicule"].queryset = Vehicule.objects.filter(entreprise__gerant=user)
            self.fields["statut"].choices = [
                (Offre.Statut.PROPOSEE, "Proposee"),
                (Offre.Statut.RETIREE, "Retiree"),
            ]
