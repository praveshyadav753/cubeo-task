from django.shortcuts import render
from cart.models import CartItem
from rest_framework.views import APIView
import rest_framework.response as response
class getItems(APIView):
    def get(self,request):
        
        # items = CartItem.objects.filter(user=user)
        items =CartItem.objects.all()
        item_list = [{"name" : item.name, "quantity": item.quantity, "time":item.created_at} for item in items]
    
        return response.Response(item_list)


class delete_item(APIView):
    def delete(self,request,id):
        # user = request.user
        item = CartItem.objects.get(name=id)
        item.delete()
        return response.Response({"message":"item deleted"})


class update_item(APIView):
    def put(self,request,name):
        # user = request.user
        item = CartItem.objects.get(name=name)
        quantity = request.data.get("quantity")
        item.quantity = quantity
        item.save()
        return response.Response({"message":"item updated"})

