from rest_framework import serializers
from.models import Product

class ProductSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()

    class Meta:
        model = Product 
        fields = ["id",   "title",   "description",   "stock_count",   "has_stock",   "price",  "like_count"]


    def get_like_count(self,  obj):
        return obj.product_likes.count()