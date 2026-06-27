from django.shortcuts import render, redirect
from .models import*
from django.http import HttpResponse
from django.contrib.auth import login, logout, authenticate
# Create your views here.

def registerPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        username_exist = UserModel.objects.filter(username = username)
        email_exist = UserModel.objects.filter(email = email)

        if email_exist & username_exist:
            return HttpResponse("user already exist")
        else:
            if password == confirm_password:
                UserModel.objects.create_user(
                    username = username,
                    email = email,
                    password = password
                )
        
                return redirect('loginPage')
    return render(request, "auth/register.html")        

def loginPage(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username, password = password)
        if user:
            login(request, user)
            return redirect('dashboardPage')
    return render(request, "auth/login.html")

def dashboardPage(request):
    return render(request, "pages/dashboard.html")

