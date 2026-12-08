from django.contrib import messages

from django.contrib.auth import login

from django.contrib.auth.decorators import login_required

from django.shortcuts import render
from django.shortcuts import redirect

from .forms import RegistrationForm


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
