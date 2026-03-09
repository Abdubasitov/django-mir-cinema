from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('afisha/', views.afisha, name='afisha'),
    path('film/<slug:slug>/', views.film_detail, name='film_detail'),
    path('schedule/', views.schedule, name='schedule'),
    path('promo/', views.promo, name='promo'),
    path('contacts/', views.contacts, name='contacts'),
    path('seats/', views.seats, name='seats'),
]
