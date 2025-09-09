from .models import Booking, Property, Review, User
from rest_framework import serializers
from .models import *


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'phone_number', 'avatar']


class UserSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserSerializer
        fields = ['first_name', 'last_name']


class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ['id', 'name', 'icon']


class PropertyImageSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)
    is_active = serializers.BooleanField(read_only=True)

    class Meta:
        model = Property
        fields =[
            'id', 'title', 'description', 'price_per_night',
            'city', 'address', 'property_type', 'rules',
            'max_guests', 'bedrooms', 'bathrooms',
            'owner', 'amenities', 'is_active',
        ]


class PropertySerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)

    class Meta:
        model = Property
        fields = ['id', 'images']



class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'property', 'guest', 'check_in', 'check_out', 'status', 'created_at']
        read_only_fields = ['id', 'guest', 'status', 'created_at']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'property', 'guest', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'guest', 'created_at']

