# config/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from accounts.forms import EmailAuthenticationForm

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("accounts/login/", auth_views.LoginView.as_view(
        authentication_form=EmailAuthenticationForm,
        template_name="registration/login.html"
    ), name="login"),
    path("accounts/", include("django.contrib.auth.urls")),  # logout 등 나머지 auth URL들
]
