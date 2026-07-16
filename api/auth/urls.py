from django.urls import path

from .api_views import custom_login, custom_register, profile, change_password



urlpatterns = [
    path("login/", custom_login),
    path("register/", custom_register),
    path("profile/", profile),
    path("change-password/", change_password),
]