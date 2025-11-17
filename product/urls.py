from django.urls import path
from .import views

urlpatterns = [
    path("products/",  views.product_list,  name="product_list"),
    path("create_product/",  views.create_product,  name="create_product"),
    path("update_product/<int:pk>/",  views.update_product,  name="update_product"),
    path("delete_product/<int:pk>/",  views.delete_product,  name="delete_product"),
]