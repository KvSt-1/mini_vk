from .models import Like
from .serializers import LikeSerializer
from rest_framework import viewsets


class LikeViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
