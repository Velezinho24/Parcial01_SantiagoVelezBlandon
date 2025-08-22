from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomePageView.as_view(), name='home'),
    #path('flight_register/', views.flight_register, name='flight_register'),
    #path('flight_list/', views.flight_list, name='flight_list'),
    #path('flight_statistics/', views.flight_statistics, name='flight_statistics'),
]
