import random
import re
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens  import RefreshToken 
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from datetime import timedelta


# from .models import OTP

global otp_code
class RequestOTPView(APIView):
    
    
    def post(self, request):
        User = get_user_model()
        email= request.data.get('email')
        print(email)
       
        user = User.objects.filter(email=email).first()
        print(user)
        if not user:
            username = email.split('@')[0]  
            if User.objects.filter(username=username).exists():
                return Response({'error': 'Username already exists.'})
            user = User.objects.create_user(username=username, email=email)
            
        

        # Generate and send OTP
        otp_code = generate_otp(user)
        print(otp_code)
        send_otp_via_email(otp_code,user)
        return Response({'message': "otp send "}, status=status.HTTP_200_OK)

class VerifyOTPView(APIView):
    def post(self ,request):
                otp= request.data.get('otp')
                email = request.data.get('email')
                if (otp==otp_code):
                    user = get_user_model().objects.get(email=email)
                    refresh = RefreshToken.for_user(user)
                    access_token = str(refresh.access_token)
                

                    response = Response({
                        'message': 'OTP verified successfully.',
                    }, status=status.HTTP_200_OK)

                    response.set_cookie(
                        'access_token', access_token ,httponly=True, secure=False
                    )
                    response.set_cookie(
                        'refresh_token', str(refresh), max_age=timedelta(days=7), httponly=True, secure=False
                    )




def generate_otp(user):
    otp_code = random.randint(1000, 9999 )# Generate a 6-digit OTP
    
    
    # OTP.objects.create(user=user, otp_code=str(otp_code))
    return otp_code
    
def send_otp_via_email(otp,user):
    subject = "Your otp code"
    message = f"""
    <p>Dear {user.username or 'User'},</p>
    <p> your otp for login is  {otp}</p>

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