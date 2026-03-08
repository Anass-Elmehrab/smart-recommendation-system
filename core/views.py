from django.shortcuts import render

def landing(request):
    return render(request, 'landing.html')

def dashboard(request):
    return render(request, 'dashboard.html')

def login_view(request):
    return render(request, 'login.html')

def register(request):
    return render(request, 'register.html')

def error_404(request):
    return render(request, 'error_404.html')

def admin_analytics(request):
    return render(request, 'admin_analytics.html')

def profile_settings(request):
    return render(request, 'profile_settings.html')

def content_detail(request, id):
    return render(request, 'content_detail.html', {'id': id})

def onboarding(request):
    return render(request, 'onboarding.html')

def trending(request):
    return render(request, 'trending.html')
