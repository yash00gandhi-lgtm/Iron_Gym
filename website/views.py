from django.shortcuts import render

def home(request):
    return render(request, 'index1.html')

def about(request):
    return render(request, 'about1.html')

def contact(request):
    return render(request, 'contact.html')

def pricing(request):
    return render(request, 'pricing.html')

def programs(request):
    return render(request, 'programs.html')

def trainers(request):
    return render(request, 'trainers.html')

def login_view(request):
    return render(request, 'login.html')

def dashboard(request):
    return render(request, 'dashboard.html')