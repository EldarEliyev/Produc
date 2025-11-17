from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from.models import Product,  Like 
from.serializers import ProductSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework import status

@swagger_auto_schema(
    method="post",
    operation_description="Producta like elave edir ve ya silir.",
    responses={200:  openapi.Response("Like status",  schema=openapi.Schema(type=openapi.TYPE_OBJECT,  properties={"message":  openapi.Schema(type=openapi.TYPE_STRING),  "like_count":  openapi.Schema(type=openapi.TYPE_INTEGER)}))}
)
@api_view(['POST'])
def toggle_like(request,  pk):
    product_item = get_object_or_404(Product,  pk=pk)
    like = Like.objects.filter(product=product_item).first()

    if like:
        like.delete()
        message = "Like removed"
    else:
        Like.objects.create(product=product_item)
        message = "Like added successfully"

    return Response({"message":  message,  "like_count":  product_item.product_likes.count()})

@swagger_auto_schema(
    method="get",
    operation_description="Butun productlari siyahi seklinde qaytarir.",
    responses={200: ProductSerializer(many=True)}
)

@api_view(['GET'])
def product_list(request):
    product = Product.objects.all()
    serializer = ProductSerializer(product,  many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method="post",
    operation_description="Yeni product yaradir.",
    request_body=ProductSerializer,
    responses={201: ProductSerializer}
)

@api_view(['POST'])
def create_product(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,  status=status.HTTP_201_CREATED)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method="get",
    operation_description="Productun detallarini gosterir.",
    responses={200: ProductSerializer,  404: "Product Not found"}
)

@api_view(['GET'])
def product_detail(request,  pk):
    product = get_object_or_404(Product,  pk=pk)
    serializer = ProductSerializer(product)
    return Response(serializer.data)


@swagger_auto_schema(
    method="put",
    operation_description="Productu tam yenileyir.",
    request_body=ProductSerializer,
    responses={200: ProductSerializer}
)

@api_view(['PUT'])
def update_product(request,  pk):
    product_item = get_object_or_404(Product,  pk=pk)
    serializer = ProductSerializer(product_item,  data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method="patch",
    operation_description="Productu qismen yenileyir.",
    request_body=ProductSerializer,
    responses={200: ProductSerializer}
)

@api_view(['PATCH'])
def partial_update_product(request,  pk):
    product = get_object_or_404(Product,  pk=pk)
    serializer = ProductSerializer(product,  data=request.data,  partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method="delete",
    operation_description="Product silir.",
    responses={204:  "Deleted"}
)

@api_view(['DELETE'])
def delete_product(request,  pk):
    product = get_object_or_404(Product,  pk=pk)
    product.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@swagger_auto_schema(
    method="get",
    manual_parameters=[
        openapi.Parameter(
            'keyword', openapi.IN_PATH, description="Axtaris sozu", type=openapi.TYPE_STRING
        ),
    ],
    operation_description="Basliga görə axtaris aparir.",
    responses={200: ProductSerializer(many=True)}
)

@api_view(['GET'])
def search_product(request,  keyword):
    product_item = Product.objects.filter(title__icontains=keyword)
    serializer = ProductSerializer(product_item,  many=True)
    return Response(serializer.data)


@swagger_auto_schema(
    method="get",
    operation_description="En son productu qaytarir.",
    responses={200: ProductSerializer}
)

@api_view(['GET'])
def product_latest(request):
    product_item = Product.objects.order_by("-created_at").first()
    if product_item:
        serializer = ProductSerializer(product_item)
        return Response(serializer.data)
    return Response({"detail": "No product found."},  status=status.HTTP_404_NOT_FOUND)


@swagger_auto_schema(
    method='get',
    operation_description="Productlarin umumi sayini qaytarir.",
    responses={200: openapi.Response("Count", schema=openapi.Schema(type=openapi.TYPE_OBJECT, properties={
        'count': openapi.Schema(type=openapi.TYPE_INTEGER)
    }))}
)

@api_view(['GET'])
def product_count(request):
    count = Product.objects.count()
    return Response({'count':  count})

@swagger_auto_schema(
    method="delete",
    operation_description="Butun productlari silir.",
    responses={204:  "All Product deleted"}
)

@api_view(['DELETE'])
def delete_all_product(request):
    Product.objects.all().delete()
    return Response(status=status.HTTP_204_NO_CONTENT)