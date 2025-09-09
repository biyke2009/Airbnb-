from django_filters.rest_framework import DjangoFilterBackend
from .models import Property, User, Review, Booking
from .serializers import ReviewSerializer, BookingSerializer, UserSerializer, PropertySerializer
from rest_framework import viewsets, generics, filters
from .permissions import IsAdmin, IsHost, IsOwnerOrAdmin, IsGuest
from rest_framework.permissions import IsAuthenticated, AllowAny


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return User.objects.filter(id=self.request.user.id)


class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [IsHost | IsAdmin]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['city', 'property_type', 'max_guests', 'price_per_night', 'amenities']
    search_fields = ['title', 'description']
    ordering_fields = ['price_per_night', 'rating', 'created_at']


class PropertyRetrieveAPIView(generics.RetrieveAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    permission_classes = [AllowAny]



class PropertyListAPIView(generics.ListAPIView):
    serializer_class = PropertySerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        user = self.request.user

        if user.is_authenticated and getattr(user, 'role', None) == 'host':
            return Property.objects.filter(owner=user)

        return Property.objects.all()



class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsGuest | IsAdmin]


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['guest', 'property',]
