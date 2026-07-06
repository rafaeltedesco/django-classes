from django.shortcuts import render, get_object_or_404
from . import models
from django.db.models import Q

PRODUCT_TEMPLATES = ""


def list_all(request):
    products = models.Product.objects.all()
    categories = models.Category.objects.all()
    query = request.GET.get("query", None)

    if query:
        products = products.filter(Q(name__icontains=query))

    category_id = request.GET.get("category", None)
    if category_id:
        products = products.filter(category_id=category_id)

    sort = request.GET.get("sort", None)

    if sort == "price_asc":
        products = products.order_by("price")
    elif sort == "price_desc":
        products = products.order_by("-price")

    return render(
        request, "products/index.html", {"products": products, "categories": categories}
    )


def detail(request, product_id):
    product = get_object_or_404(models.Product, pk=product_id)
    return render(request, "products/detail.html", {"product": product})
