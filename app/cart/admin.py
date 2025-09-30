from django.contrib import admin

# Register your models here.
from .models import CartItem, auth_user

admin.site.register(CartItem)
# admin.site.register(auth_user)
