from .models import Profile
from .serializers import ProfileSerializer,CreateUserSerializer
from rest_framework import viewsets
from rest_framework import generics
from rest_framework.permissions import AllowAny


class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class = CreateUserSerializer
    permission_classes = [AllowAny]