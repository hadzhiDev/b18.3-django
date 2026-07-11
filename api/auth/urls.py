from django.urls import path

from .api_views import custom_login, custom_register



urlpatterns = [
    path("login/", custom_login),
    path("register/", custom_register),
    
]