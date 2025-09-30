from django.contrib import admin
from django.urls import path
from django.urls import include
from .views import cartview
from .views import cartview

urlpatterns = [
  
    path('add-to-cart/', cartview.as_view(), name='add-to-cart'),
]