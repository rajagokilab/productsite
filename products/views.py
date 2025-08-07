from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Product
from django.db.models import Q

def product_list(request):
    query = request.GET.get('q', '')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    availability = request.GET.get('is_available')

    products = Product.objects.all()

    # Filter by search query (name or brand)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(brand__icontains=query))
    
    # Filter by price range
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    
    # Filter by availability
    if availability in ['true', 'false']:
        products = products.filter(is_available=(availability == 'true'))
    
    # Important: Order queryset for pagination
    products = products.order_by('id')

    paginator = Paginator(products, 10)  # 10 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'total_results': paginator.count,
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
        'availability': availability,
    }
    return render(request, 'products/product_list.html', context)
