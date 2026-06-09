from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('login/', views.login_view, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('ia/', views.ia_definition, name='ia_definition'),
    path('redes-neuronales/', views.neural_networks, name='neural_networks'),
    path('tipos-redes/', views.network_types, name='network_types'),
]
