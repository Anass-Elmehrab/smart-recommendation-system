from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('error_404/', views.error_404, name='error_404'),
    path('admin_analytics/', views.admin_analytics, name='admin_analytics'),
    path('profile_settings/', views.profile_settings, name='profile_settings'),
    path('watch/<int:id>/', views.content_detail, name='content_detail'),
    path('onboarding/', views.onboarding, name='onboarding'),
    path('trending/', views.trending, name='trending'),
]
