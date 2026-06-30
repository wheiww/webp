from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from catalog.models import Product
from orders.models import Customer, Order, OrderItem, Payment


def get_or_create_customer(user):
    customer, created = Customer.objects.get_or_create(
        user=user,
        defaults={'full_name': user.username, 'address': '', 'email': user.email}
    )
    return customer


def get_cart_order(user):
    customer = get_or_create_customer(user)
    order, created = Order.objects.get_or_create(customer=customer, is_cart=True)
    return order


@login_required(login_url='accounts:login')
def cart(request):
    order = get_cart_order(request.user)
    items = order.items.all()
    total = order.get_total()
    return render(request, 'orders/cart.html', {'cart_items': items, 'total': total})


@login_required(login_url='accounts:login')
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    order = get_cart_order(request.user)
    item, created = OrderItem.objects.get_or_create(
        order=order, product=product,
        defaults={'price': product.price, 'quantity': 1}
    )
    if not created:
        item.quantity += 1
        item.save()
    return redirect('orders:cart')


@login_required(login_url='accounts:login')
def remove_from_cart(request, product_id):
    order = get_cart_order(request.user)
    OrderItem.objects.filter(order=order, product_id=product_id).delete()
    return redirect('orders:cart')


@login_required(login_url='accounts:login')
def checkout(request):
    order = get_cart_order(request.user)
    items = order.items.all()
    if not items.exists():
        return redirect('orders:cart')

    total = order.get_total()

    if request.method == 'POST':
        customer = order.customer
        customer.full_name = request.POST.get('full_name')
        customer.email = request.POST.get('email')
        customer.address = request.POST.get('address')
        customer.save()

        order.is_cart = False
        order.shipped_at = timezone.now()
        order.save()

        Payment.objects.create(customer=customer, amount=total)
        return redirect('orders:order_history')

    return render(request, 'orders/checkout.html', {'cart_items': items, 'total': total})


@login_required(login_url='accounts:login')
def order_history(request):
    customer = get_or_create_customer(request.user)
    orders = Order.objects.filter(customer=customer, is_cart=False).order_by('-shipped_at')
    return render(request, 'orders/order_history.html', {'orders': orders})