from django.contrib import admin
from catalog.models import Category, Product


class ProductAdmin(admin.ModelAdmin):
    exclude = ('slug',)
    list_display = ('name', 'category', 'price', 'weight')
    list_filter = ('category',)


admin.site.register(Category)
admin.site.register(Product, ProductAdmin)