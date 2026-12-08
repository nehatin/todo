"""
Представления приложения accounts.
"""

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import (
    redirect,
    render,
)

from .forms import RegistrationForm
from .models import TelegramProfile
from .telegram_auth import (
    check_telegram_auth
)


def register_view(request):
    """
    Регистрация нового пользователя.
    """

    if request.user.is_authenticated:

        return redirect(
            "home"
        )

    if request.method == "POST":

        form = RegistrationForm(
            request.POST
        )

        if form.is_valid():

            user = form.save()

            login(
                request,
                user
            )

            messages.success(
                request,
                "Регистрация завершена."
            )

            return redirect(
                "home"
            )

    else:

        form = RegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form
        }
    )


@login_required
def profile_view(request):
    """
    Личный кабинет пользователя.
    """

    profile = (
        TelegramProfile.objects
        .filter(
            user=request.user
        )
        .first()
    )

    return render(
        request,
        "accounts/profile.html",
        {
            "profile_user": request.user,
            "telegram_profile": profile,
        }
    )


def telegram_login(request):
    """
    Авторизация через Telegram Login Widget.
    """

    auth_data = request.GET.dict()

    if not auth_data:

        messages.error(
            request,
            "Не получены данные Telegram."
        )

        return redirect(
            "login"
        )

    if not check_telegram_auth(
            auth_data.copy()):

        messages.error(
            request,
            "Ошибка проверки Telegram."
        )

        return redirect(
            "login"
        )

    telegram_id = auth_data.get("id")

    first_name = auth_data.get(
        "first_name",
        ""
    )

    last_name = auth_data.get(
        "last_name",
        ""
    )

    username = auth_data.get(
        "username",
        ""
    )

    if not telegram_id:

        messages.error(
            request,
            "Telegram ID отсутствует."
        )

        return redirect(
            "login"
        )

    profile = (
        TelegramProfile.objects
        .filter(
            telegram_id=telegram_id
        )
        .select_related(
            "user"
        )
        .first()
    )

    if profile:

        login(
            request,
            profile.user
        )

        messages.success(
            request,
            "Успешный вход через Telegram."
        )

        return redirect(
            "home"
        )

    generated_username = (
        username
        or f"tg_{telegram_id}"
    )

    unique_username = (
        generated_username
    )

    counter = 1

    while User.objects.filter(
            username=unique_username
    ).exists():

        counter += 1

        unique_username = (
            f"{generated_username}_{counter}"
        )

    user = User.objects.create(
        username=unique_username
    )

    TelegramProfile.objects.create(

        user=user,

        telegram_id=telegram_id,

        username=username,

        first_name=first_name,

        last_name=last_name
    )

    login(
        request,
        user
    )

    messages.success(
        request,
        "Аккаунт создан через Telegram."
    )

    return redirect(
        "home"
    )
