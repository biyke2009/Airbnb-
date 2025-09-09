from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from .models import *



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = Review
    filter_backends = [DjangoFilterBackend]
    filterset_class = Review