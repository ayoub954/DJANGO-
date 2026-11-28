from django import forms

from EntreprisesApp.models import Entreprise

from .models import Vehicule


class VehiculeForm(forms.ModelForm):
    class Meta:
        model = Vehicule
        fields = ["immatriculation", "type_vehicule", "capacite_kg", "disponible", "entreprise"]

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        if not user.est_admin:
            self.fields["entreprise"].queryset = Entreprise.objects.filter(
                gerant=user, type_entreprise="transporteur"
            )
