from django.urls import path,include
from rest_framework import routers

from . import views

app_name = 'api'

router = routers.DefaultRouter()
router.register(r'products', views.ProductViewSet)
urlpatterns = [
    # path('products/', views.ProductListAPIView.as_view(), name='product_list_api'),
    # path('products-detail/<int:pk>', views.ProductDetailAPIView.as_view(), name='product_detail_api'),
    path('',include(router.urls)),
    path('users/', views.UserListAPIView.as_view(), name='user_list_api'),
    path('register/',views.RegisterAPIView.as_view(), name='register_api'),
    path('orders/',views.OrderAPIView.as_view(),name='order_list_api'),
    path('orders/<int:pk>/',views.OrderDetailAPIView.as_view(),name='order_detail_api'),
    path('comment/',views.CommentAPIView.as_view(),name='comment_api'),
]