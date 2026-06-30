from django.urls import path
from catalog import views

app_name = 'catalog'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('catalog/', views.catalog, name='catalog'),
    path('catalog/<slug:slug>/', views.product_detail, name='product_detail'),
    path('about/', views.about, name='about'),
]