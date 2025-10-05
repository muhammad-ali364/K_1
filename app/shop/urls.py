from django.urls import path

from rest_framework.routers import DefaultRouter
from app.shop.views import ProductViewSet

router = DefaultRouter()
router.register(r'product',ProductViewSet, basename='product-list')

urlpatterns = [
    
]

urlpatterns += router.urls