from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView
from EntreprisesApp.views import inscriptionView, profil
from django.urls import include, path, reverse_lazy
from django.views.generic import RedirectView
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from ExpeditionsApp.api_views import ExpeditionViewSet

router = DefaultRouter()
router.register("expeditions", ExpeditionViewSet)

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
    path("api/", include(router.urls)),
    path("api-auth/", include("rest_framework.urls")),
    # Authentification classique par Token (1re partie du cours), remplacee par JWT :
    # path("api/token/", obtain_auth_token),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/auth/token/verify/", TokenVerifyView.as_view(), name="token_verify"),
]
