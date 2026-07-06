from django.db import models

"""
# Product Information
# Each product should have the following fields:
# Product Name
# Price
# Category (e.g., Laptop, Phone, Camera, Headphones)
# Product Image
"""


class Category(models.Model):
    name = models.CharField(max_length=50)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="products"
    )
    image = models.ImageField(upload_to="products/")

    def __str__(self):
        return self.name
