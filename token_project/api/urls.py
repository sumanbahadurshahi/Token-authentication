from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views


urlpatterns = [

    # Home
    path(
        '',
        views.home,
        name='home'
    ),

    # Get Token
    path(
        'auth-token/',
        obtain_auth_token,
        name='auth-token'
    ),

    # Normal User
    path(
        'profile/',
        views.profile,
        name='profile'
    ),

    # Admin Only
    path(
        'admin-panel/',
        views.admin_panel,
        name='admin-panel'
    ),
]