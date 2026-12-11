from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Product
from .serializers import ProductSerializer
from rest_framework import status



# Create your views here.

@api_view(['GET'])
def welcomeview(request):

    return Response({"message": "You are welcome to mykolo"})


@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == "POST":
        data = request.data
        serializer = ProductSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    else:
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["GET","PUT", "PATCH", "DELETE"])
def product_detail(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "PUT" or request.method == "PATCH":
        data = request.data
        if request.method == "PUT":
            serializer = ProductSerializer(data=data, instance=product)
        else:
            serializer = ProductSerializer(data=data, instance=product, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == "DELETE":
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    else:
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
