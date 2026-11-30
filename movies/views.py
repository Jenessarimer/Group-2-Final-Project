from django.shortcuts import render, redirect
from django.contrib.auth.models import User

from .forms import UserRegistrationForm
from .models import UserProfile


def register(request):

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                password=form.cleaned_data["password"]
            )

            UserProfile.objects.create(
                user=user,
                date_of_birth=form.cleaned_data[
                    "date_of_birth"
                ]
            )

            return redirect("/admin")

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "movies/register.html",
        {"form": form}
    )