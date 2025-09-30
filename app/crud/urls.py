from django.contrib import admin
from django.urls import path
from django.urls import include
from .views import delete_item, getItems, update_item

urlpatterns = [
    path('delete/<str:id>/', delete_item.as_view(), name='delete-item'),
    path('getitem/', getItems.as_view(), name='get-items'),
    path('update/<str:name>/', update_item.as_view(), name='update-item'),
]
