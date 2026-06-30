from django.db import models
from django.contrib.auth.models import User
from catalog.models import Product


class Customer(models.Model):
    full_name = models.CharField(max_length=200)
    address = models.TextField()
    email = models.EmailField()
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.full_name


class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='orders')
    shipped_at = models.DateTimeField(null=True, blank=True)
    is_cart = models.BooleanField(default=True)

    def __str__(self):
        return f'Order #{self.id} — {self.customer}'

    def get_total(self):
        return sum(item.price * item.quantity for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def get_subtotal(self):
        return self.price * self.quantity

    def __str__(self):
        return f'{self.product.name} x{self.quantity}'


class Payment(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='payments')
    paid_at = models.DateTimeField(auto_now_add=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'Payment #{self.id} — ${self.amount}'