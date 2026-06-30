from django.shortcuts import render, get_object_or_404
from catalog.models import Category, Product


def homepage(request):
    categories = Category.objects.all()
    featured_products = Product.objects.all()[:8]
    return render(request, 'catalog/homepage.html', {
        'categories': categories,
        'featured_products': featured_products,
    })


def catalog(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)
    return render(request, 'catalog/catalog.html', {
        'products': products,
        'categories': categories,
        'selected_category': category_id,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'catalog/product_detail.html', {'product': product})


def about(request):
    return render(request, 'catalog/about.html')