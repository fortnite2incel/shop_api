from rest_framework import serializers
from .models import Category, Product, Review

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = 'id name'
class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = 'id name'.split(',')


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = 'id text product'

class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = 'id product'.split(',')


class ProductSerializer(serializers.ModelSerializer):
    price_with_currency = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['id', 'title', 'category', 'description', 'price', 'price_with_currency']
    def get_price_with_currency(self, obj):
        return f"{obj.price} USD"  

class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = 'id title category'.split(',')
    def get_price(self, obj):
        return f"${obj.price}"