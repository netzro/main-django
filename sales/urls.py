# sales/urls.py

from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/<int:customer_id>/', views.customer_detail, name='customer_detail'),
    path('companies/<int:company_id>/', views.company_detail, name='company_detail'),
    path('reports/', views.sales_report, name='sales_report'),
    path('api/sales-data/', views.api_sales_data, name='api_sales_data'),
]

