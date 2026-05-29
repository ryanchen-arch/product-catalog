from django.urls import path
from .views import product_list

# URL routes for the catalog app
urlpatterns = [
    path('', product_list, name='product_list'),
]