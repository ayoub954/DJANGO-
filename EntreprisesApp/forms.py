from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Entreprise, Utilisateur


class EntrepriseForm(forms.ModelForm):
    class Meta:
        model = Entreprise
        fields = ["raison_sociale", "matricule_fiscal", "type_entreprise", "adresse", "gerant"]

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        if not user.est_admin:
            del self.fields["gerant"]


class InscriptionForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Utilisateur
        fields = ["username", "email", "telephone", "role"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["role"].choices = [("chargeur", "Chargeur"), ("transporteur", "Transporteur")]


class ProfilForm(forms.ModelForm):
    class Meta:
        model = Utilisateur
        fields = ["username", "first_name", "last_name", "email", "telephone"]
