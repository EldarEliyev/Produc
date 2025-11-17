from django.urls import path
from . import swagger_api_views as views
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

# 🔹 Swagger əsas ayarları
schema_view = get_schema_view(
    openapi.Info(
        title="Product API",
        default_version="v1",
        description="📘 Product və Like əməliyyatlarını idarə edən API.",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="support@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # 🔸 Product CRUD və əlavə endpointlər
    path("products/", views.product_list, name="product-list"),
    path("products/create/", views.create_product, name="product-create"),
    path("products/<int:pk>/", views.product_detail, name="product-detail"),
    path("products/<int:pk>/update/", views.update_product, name="product-update"),
    path("products/<int:pk>/partial-update/", views.partial_update_product, name="product-partial-update"),
    path("products/<int:pk>/delete/", views.delete_product, name="product-delete"),
    path("products/<int:pk>/like/", views.toggle_like, name="product-toggle-like"),

    # 🔸 Əlavə API-lər
    path("products/search/<str:keyword>/", views.search_product, name="product-search"),
    path("products/latest/", views.product_latest, name="product-latest"),
    path("products/count/", views.product_count, name="product-count"),
    path("products/delete-all/", views.delete_all_product, name="product-delete-all"),

    # 🔹 Swagger UI və Redoc endpointləri
    path("swagger/", schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path("redoc/", schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
