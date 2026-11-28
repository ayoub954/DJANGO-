from django import forms

from EntreprisesApp.models import Entreprise

from .models import Expedition


class ExpeditionForm(forms.ModelForm):
    class Meta:
        model = Expedition
        fields = "__all__"
        exclude = ["reference", "created_at", "updated_at"]
        widgets = {
            "date_souhaitee": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, user, **kwargs):
        super().__init__(*args, **kwargs)
        if not user.est_admin:
            self.fields["entreprise"].queryset = Entreprise.objects.filter(
                gerant=user, type_entreprise="chargeur"
            )
