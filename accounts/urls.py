from django.urls import path

from django.contrib.auth import views as auth_views

from .views import register_view
from .views import profile_view
from .views import telegram_login

urlpatterns = [

    path(
        "register/",
        register_view,
        name="register"
    ),

    path(
        "profile/",
        profile_view,
        name="profile"
    ),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="accounts/login.html"
        ),
        name="login"
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout"
    ),

    path(
    "telegram-login/",
    telegram_login,
    name="telegram_login"
    ),
    
]
