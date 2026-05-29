from django.shortcuts import render
from django.db.models import Count, Q
from .forms import ProductSearchForm
from .models import Product

# Create your views here.
def product_list(request):
    # Optimize queries for category and tags
    products = Product.objects.select_related('category').prefetch_related('tags').all()
    form = ProductSearchForm(request.GET or None)

    if form.is_valid():
        search = form.cleaned_data.get('search')
        category = form.cleaned_data.get('category')
        tags = form.cleaned_data.get('tags')

        if search:
            # Search products by keyword in description or name
            products = products.filter(
                Q(description__icontains=search) |
                Q(name__icontains=search)
            )

        if category:
            products = products.filter(category=category)

        if tags:
            # Filter products that have all selected tags
            for tag in tags:
                products = products.filter(tags=tag)

    context = {
        'form': form,
        'products': products
    }

    return render(request, 'catalog/product_list.html', context)