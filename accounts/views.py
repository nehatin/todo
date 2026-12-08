from django.contrib import messages

from django.contrib.auth import login

from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.shortcuts import redirect

from .forms import RegistrationForm

from django.contrib.auth.models import User

from .models import TelegramProfile

def register_view(request):
    """
    Регистрация пользователя.
    """

    if request.user.is_authenticated:
        return redirect("/")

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

            return redirect("/")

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
    Личный кабинет.
    """

    return render(
        request,
        "accounts/profile.html"
    )


def telegram_login(request):
    """
    Авторизация через Telegram Widget.
    """

    telegram_id = request.GET.get("id")

    first_name = request.GET.get(
        "first_name",
        ""
    )

    last_name = request.GET.get(
        "last_name",
        ""
    )

    username = request.GET.get(
        "username",
        ""
    )

    if not telegram_id:
        return redirect("login")

    profile = (
        TelegramProfile.objects
        .filter(
            telegram_id=telegram_id
        )
        .first()
    )

    if profile:

        login(
            request,
            profile.user
        )

        return redirect("/")

    generated_username = (
        username
        or f"tg_{telegram_id}"
    )

    counter = 1

    unique_username = generated_username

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

    return redirect("/")



