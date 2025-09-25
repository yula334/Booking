from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from auth_system.forms import CustomUserCreationForm

def user_login(request):
    if request.method == "GET":
        form = AuthenticationForm()
    elif request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("main_page")

    return render(request=request, template_name="auth_system/login.html", context={"form":form})

def user_logout(request):
    logout(request)
    return redirect("main_page")

def register(request):
    if request.method == "GET":
        form = CustomUserCreationForm()
    elif request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("main_page")

    return render(request=request, template_name="auth_system/register.html", context={"form":form})