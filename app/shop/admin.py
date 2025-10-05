from django.contrib import admin
from app.shop.models import Product, Order

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "price", "stock")  # поля, которые будут видны в списке
    list_editable = ("price", "stock")               # редактировать прямо в списке
    search_fields = ("name",)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "product", "quantity", "created_at")
    list_filter = ("created_at", "user")
