from django.urls import path;	#new
from SamApp1 import views;

urlpatterns = [
	path('first/', views.f1),
	path('second/', views.f2),
];
