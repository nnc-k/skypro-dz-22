from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from catalog.models import Product


def home(request: HttpRequest) -> HttpResponse:
    products = Product.objects.all()
    return render(request, "home.html", {"products": products})


def contacts(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        print(f"\nНовое сообщение от {name} ({email}):\n{message}\n")
        return render(request, "contacts.html", {"success": True})
    return render(request, "contacts.html")


def product_detail(request: HttpRequest, pk: int) -> HttpResponse:
    product = get_object_or_404(Product, pk=pk)
    return render(request, "product_detail.html", {"product": product})
