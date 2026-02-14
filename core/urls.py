"""
URL configuration for core application.
"""
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('simulate/', views.simulate, name='simulate'),
    path('health/', views.health_check, name='health'),
]
