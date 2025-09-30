from django.shortcuts import render
from django.contrib.auth import get_user_model
from rest_framework.views import APIView
from django.conf import settings
from django.utils import timezone
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.utils.timezone import now
from datetime import timedelta, datetime
from .models import CartItem
from celery import shared_task
from rest_framework import response


user=get_user_model()
class cartview(APIView):
    def post(self,request):
        # user= request.user
        cart = request.data
        
        # item = CartItem.objects.filter(name=item.name)
        item= cart.get("name")
        quantity = cart.get("quantity", 1)

        # item = get_object_or_404(CartItem, name=item)

        cart_item, created = CartItem.objects.get_or_create(name=item)
        if not created:
            cart_item.quantity += quantity  
        cart_item.save()
        return response.Response({"message": "Cart updated successfully."})
        



def send_email(items):
    subject = "Your cart; is missing "
    message = f"""
    <p>Dear {user.username or 'User'},</p>
    <p> your cart is missing {items}</p>

    <br>
    <p>Thank you,<br> Team ...</p>
    """
    try:
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER, 
            [user.email],
            fail_silently=False,
            html_message=message  
        )
    except Exception as e:
            print(f"Failed to send email: {e}")        
 
@shared_task
def notification():
    print("notification task running")
    # cartitem= [{"id":1,"name":"item1","quantity":2 ,"created_at":datetime(2023, 11, 1, 12, 0) },{"id":2,"name":"item2","quantity":2, "creted_at": datetime(2023, 10, 1, 12, 0)}]

    cart = CartItem.objects.all()
    now = timezone.now()
    one_day_ago = now - timedelta(days=1)
    if not cart:
        print("cart is empty")  
    else:
       items  = CartItem.objects.filter(created_at__lte=one_day_ago)
    if items:
        send_email(items)
        
        
        
        
        
        


