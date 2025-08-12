# sales/urls.py

from django.urls import path
from . import views

app_name = 'weather_app'

urlpatterns = [
    path('', views.index, name='index'),
    #path('customers/', views.customer_list, name='customer_list'),

]