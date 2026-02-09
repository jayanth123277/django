from django.urls import path;	#new
from SamApp2 import views;

urlpatterns = [
	path('third/', views.f3),
	path('fourth/', views.f4),
];
