from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('catalog:homepage')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if 'next' in request.POST:
                return redirect(request.POST['next'])
            return redirect('catalog:homepage')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    if request.method == 'POST':
        logout(request)
    return redirect('catalog:homepage')


@login_required(login_url='accounts:login')
def profile_view(request):
    from orders.models import Customer, Order
    customer, created = Customer.objects.get_or_create(
        user=request.user,
        defaults={'full_name': request.user.username, 'address': '', 'email': request.user.email}
    )
    orders = Order.objects.filter(customer=customer, is_cart=False).order_by('-shipped_at')
    return render(request, 'accounts/profile.html', {'orders': orders})