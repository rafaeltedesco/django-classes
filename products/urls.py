from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path("", views.list_all, name="catalog"),
    path("<int:product_id>", views.detail, name="detail"),
]
