# sales/views.py

from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Company, Customer, Item, Sale

def dashboard(request):
    # Get summary statistics
    total_sales_count = Sale.objects.count()
    total_customers = Customer.objects.count()
    total_items = Item.objects.count()
    total_companies = Company.objects.count()
    
    # Calculate total sales amount
    total_sales_amount = Sale.objects.aggregate(
        total=Sum('item_code__unit_price')
    )['total'] or 0
    
    # Recent sales (last 10)
    recent_sales = Sale.objects.select_related('customer', 'item_code').order_by('-date_of_payment')[:10]
    
    # Sales this month
    this_month_start = timezone.now().replace(day=1).date()
    monthly_sales = Sale.objects.filter(date_of_payment__gte=this_month_start).aggregate(
        total=Sum('item_code__unit_price'),
        count=Count('purchase_id')
    )
    
    # Top customers by number of purchases
    top_customers = Customer.objects.annotate(
        purchase_count=Count('sale')
    ).order_by('-purchase_count')[:5]
    
    context = {
        'total_sales_count': total_sales_count,
        'total_sales_amount': total_sales_amount,
        'total_customers': total_customers,
        'total_items': total_items,
        'total_companies': total_companies,
        'recent_sales': recent_sales,
        'monthly_sales': monthly_sales,
        'top_customers': top_customers,
    }
    
    return render(request, 'sales/dashboard.html', context)

def customer_list(request):
    customers = Customer.objects.order_by('last_name', 'first_name')
    return render(request, 'sales/customer_list.html', {'customers': customers})

def customer_detail(request, customer_id):
    customer = get_object_or_404(Customer, customer_id=customer_id)
    customer_sales = Sale.objects.filter(customer=customer).select_related('item_code').order_by('-date_of_payment')
    
    # Customer sales summary
    sales_summary = customer_sales.aggregate(
        total_amount=Sum('item_code__unit_price'),
        total_sales=Count('purchase_id')
    )
    
    context = {
        'customer': customer,
        'sales': customer_sales,
        'sales_summary': sales_summary,
    }
    
    return render(request, 'sales/customer_detail.html', context)

def sales_report(request):
    # Get date range from request
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    sales_queryset = Sale.objects.select_related('customer', 'item_code')
    
    if start_date:
        sales_queryset = sales_queryset.filter(date_of_payment__gte=start_date)
    if end_date:
        sales_queryset = sales_queryset.filter(date_of_payment__lte=end_date)
    
    sales = sales_queryset.order_by('-date_of_payment')
    
    # Summary statistics
    summary = sales.aggregate(
        total_amount=Sum('item_code__unit_price'),
        total_sales=Count('purchase_id'),
        avg_sale=Avg('item_code__unit_price')
    )
    
    context = {
        'sales': sales,
        'summary': summary,
        'start_date': start_date,
        'end_date': end_date,
    }
    
    return render(request, 'sales/sales_report.html', context)

def company_detail(request, company_id):
    company = get_object_or_404(Company, company_id=company_id)
    company_items = Item.objects.filter(company=company)
    
    # Get sales for this company's items
    company_sales = Sale.objects.filter(item_code__company=company).select_related('customer', 'item_code')
    
    context = {
        'company': company,
        'items': company_items,
        'sales': company_sales,
        'total_items': company_items.count(),
        'total_sales': company_sales.count(),
    }
    
    return render(request, 'sales/company_detail.html', context)

def api_sales_data(request):
    """API endpoint for sales data (useful for charts)"""
    # Last 30 days sales data
    thirty_days_ago = timezone.now().date() - timedelta(days=30)
    
    daily_sales = Sale.objects.filter(
        date_of_payment__gte=thirty_days_ago
    ).extra(
        select={'day': 'date_of_payment'}
    ).values('day').annotate(
        total=Sum('item_code__unit_price'),
        count=Count('purchase_id')
    ).order_by('day')
    
    # Convert date objects to strings for JSON serialization
    data = []
    for item in daily_sales:
        data.append({
            'day': item['day'].strftime('%Y-%m-%d'),
            'total': float(item['total'] or 0),
            'count': item['count']
        })
    
    return JsonResponse(data, safe=False)