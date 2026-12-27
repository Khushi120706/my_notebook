from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def auth_view(request):
    # LOGIN
    if request.method == "POST" and request.path.endswith("login/"):
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    # REGISTER
    if request.method == "POST" and request.path.endswith("register/"):
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Registration successful")
        return redirect('login')

    return render(request, "accounts/auth.html")

from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')