from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm
from .tasks import send_created_product_email


def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})


def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            send_created_product_email.delay(product.title)
            return redirect("product_list")
    else:
        form = ProductForm()  # GET request üçün boş form yaradılır

    return render(request, "create_product.html", {"form": form})


def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)  # GET üçün mövcud məhsul ilə form

    return render(request, "update_product.html", {"form": form})


def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("product_list")
    
    return render(request, "delete_product.html", {"product": product})
