from .views import *
from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register(r'user', UserViewSet, basename='user')
router.register(r'booking', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),
    path('user/<str:username>/', UserViewSet.as_view({'get': 'retrieve'}),name='user'),
    path('property/', PropertyRetrieveAPIView.as_view(), name='property_name'),
    path('property/<int:pk>/', PropertyRetrieveAPIView.as_view(), name='property_detail'),
    path('property_list/', PropertyListAPIView.as_view(), name='property_list'),

]
