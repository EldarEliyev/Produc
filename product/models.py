from django.db import models
from django.utils import timezone

class Comment(models.Model):
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.comment

class Product(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    has_stock = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=10,  decimal_places=2)
    image = models.ImageField(upload_to="product_image/",  null=True,  blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    stock_count = models.PositiveIntegerField(default=0)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,  null=True, blank=True)
    def __str__(self):
        return self.title
    
class Like(models.Model):
    product = models.ForeignKey(Product,  on_delete=models.CASCADE,  related_name="product_likes")

    def __str__(self):
        return str(self.product)
    
    
