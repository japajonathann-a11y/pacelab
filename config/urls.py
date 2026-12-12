from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('planos/', views.plans, name='plans'),
    path('planos/<slug:slug>/', views.plan_detail, name='plan_detail'),
    path('sobre/', views.about, name='about'),
    path('mobilidade/', views.mobility, name='mobility'),
    path('fortalecimento/', views.strength, name='strength'),
]
