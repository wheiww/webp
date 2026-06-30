from django.contrib import admin
from orders.models import Customer, Order, OrderItem, Payment


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'is_cart', 'shipped_at')
    list_filter = ('is_cart',)
    inlines = [OrderItemInline]


admin.site.register(Customer)
admin.site.register(Order, OrderAdmin)
admin.site.register(Payment)