"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from EntreprisesApp.views import inscriptionView, profil
from django.urls import include, path, reverse_lazy
from django.views.generic import RedirectView

admin.site.site_header = "TransConnect - Pilotage operations"
admin.site.site_title = "TransConnect Admin"
admin.site.index_title = "Tableau de bord de l'equipe operations"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("expeditions/", include("ExpeditionsApp.urls")),
    path("vehicules/", include("VehiculesApp.urls")),
    path("offres/", include("OffresApp.urls")),
    path("entreprises/", include("EntreprisesApp.urls")),
    path("login/", LoginView.as_view(template_name="login.html"), name="Login"),
    path("logout/", LogoutView.as_view(next_page="Login"), name="Logout"),
    path('inscription/', inscriptionView , name='inscription'),
    path("profil/", profil, name="profil"),
    path(
        "profil/mot-de-passe/",
        PasswordChangeView.as_view(template_name="mot_de_passe.html", success_url=reverse_lazy("profil")),
        name="mot_de_passe",
    ),
    path("", RedirectView.as_view(pattern_name="list"), name="accueil"),
]
