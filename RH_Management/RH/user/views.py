from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from .serializers import UserSerializer
from django.contrib.auth import authenticate

class LoginThrottle(AnonRateThrottle):
    rate = '10/minute'

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    authentication_classes = []
    throttle_classes = [LoginThrottle]

class CustomAuthToken(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []
    throttle_classes = [LoginThrottle]
    def post(self, request, *args, **kwargs):
        email, password = request.data.get('email'), request.data.get('password')
        if not isinstance(email, str) or not isinstance(password, str) or len(email) > 254 or len(password) > 256:
            return Response({'error': 'Invalid credentials'}, status=400)
        user = authenticate(request, email=email, password=password)
        if not user or not user.is_staff or not user.is_active:
            return Response({'error': 'Invalid credentials or staff access not granted'}, status=403)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({'token': token.key, 'user_id': user.pk, 'email': user.email})

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        Token.objects.filter(user=request.user).delete()
        return Response(status=204)
