# from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Avg
from .models import Category, Review, Product
from .serializers import (CategorySerializer, CategoryListSerializer, 
ReviewSerializer, ReviewListSerializer, 
ProductReviewSerializer, ProductListSerializer,
ProductReviewsSerializer,
)
# GET /api/v1/categories/
@api_view(['GET'])
def category_list_api_view(request):
    categories = Category.objects.all()
    serializer = CategoryListSerializer(categories, many=True)
    return Response(data=serializer.data)

@api_view(['GET'])
def category_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(
            data={'error': 'Category not found!'},
            status=status.HTTP_404_NOT_FOUND
        )
    data = CategorySerializer(category, many=False).data
    return Response(data=data)

@api_view(['GET'])
def review_list_api_view(request):
    reviews = Review.objects.all()
    serializer = ReviewListSerializer(reviews, many=True)
    return Response(data=serializer.data)

@api_view(['GET'])
def review_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)    
    except Review.DoesNotExist:
        return Response(data={'error':'review not found'},
                        status=status.HTTP_404_NOT_FOUND)
    data = ReviewSerializer(review, many=False).data
    return Response(data=data)


@api_view(['GET'])
def product_list_api_view(request):
    products = Product.objects.all()
    serializer = ProductListSerializer(products, many=True)
    return Response(data=serializer.data)

@api_view(['GET'])
def product_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(data={'error':'product not found'},
                                status=status.HTTP_404_NOT_FOUND)
    data = ProductReviewSerializer(product, many=False).data
    return Response(data=data)

@api_view(['GET'])
def product_review_api_view(request):
    products = (
        Product.objects.prefetch_related('reviews').annotate(rating=Avg('reviews__stars'))
    )
    serializer = ProductReviewsSerializer(products, many=True)
    return Response(data=serializer.data)