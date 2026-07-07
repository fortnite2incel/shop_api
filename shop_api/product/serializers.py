from rest_framework import serializers
from .models import Category, Product, Review

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = 'id name'

class CategoryListSerializer(serializers.ModelSerializer):
    products_count = serializers.IntegerField(read_only=True)
    class Meta:
        model = Category
        fields = 'id name products_count'.split(',')


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ('id', )

class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = 'id product'.split(',')


class ProductReviewSerializer(serializers.ModelSerializer):
    price_with_currency = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ('id','title','category', 'description', 'price','price_with_currency')
    
    def get_price_with_currency(self, obj):
        return f"{obj.price} USD"  

class ProductListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = 'id title category'.split(',')

class ProductReviewsSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    rating = serializers.FloatField(read_only=True)
    class Meta:
        model = Product
        fields = ('id', 'title', 'reviews', 'rating') 