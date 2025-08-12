# sales/admin.py

from django.contrib import admin
from .models import Company, Customer, Item, Sale

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('company_id', 'company_name', 'headquaters_phone_number')
    search_fields = ('company_name',)
    ordering = ('company_name',)

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('customer_id', 'full_name', 'email_address', 'no_of_complaints')
    search_fields = ('first_name', 'last_name', 'email_address')
    list_filter = ('no_of_complaints',)
    ordering = ('last_name', 'first_name')

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('item_code', 'item', 'unit_price', 'company')
    list_filter = ('company',)
    search_fields = ('item',)
    ordering = ('item',)
    list_select_related = ('company',)

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('purchase_id', 'customer', 'item_code', 'date_of_payment', 'total_amount')
    list_filter = ('date_of_payment', 'item_code__company')
    search_fields = ('customer__first_name', 'customer__last_name', 'item_code__item')
    list_select_related = ('customer', 'item_code', 'item_code__company')
    date_hierarchy = 'date_of_payment'
    ordering = ('-date_of_payment',)
    
    readonly_fields = ('total_amount',)