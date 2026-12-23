from rest_framework.authentication import BasicAuthentication
from rest_framework import viewsets
from .serializers import *
from rest_framework import generics
from rest_framework import views
from account.models import ShopUser
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny , IsAdminUser
from rest_framework.decorators import action
from .permissions import IsBuyerAPIView

class ProductViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAdminUser]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    @action(detail=False, methods=['get'])
    def discount_products(self,request):
        min_discount = request.query_params.get('min_discount',0)
        try:
            min_discount = int(min_discount)
        except ValueError:
            return Response({"error":"invalid value for min_discount"},status=400)

        products = self.queryset.filter(off__gt=min_discount)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def filter_products(self,request):
        price = request.query_params.get('price',0)
        try:
            price = int(price)
        except ValueError:
            return Response({"error":"invalid value for price"},status=400)
        products = self.queryset.filter(new_price__gte=price)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)


class UserListAPIView(views.APIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAdminUser]
    def get(self,request,*args,**kwargs):
        users = ShopUser.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)


class RegisterAPIView(generics.CreateAPIView):
    permission_classes = [AllowAny]
    queryset = ShopUser.objects.all()
    serializer_class = UserRegisterSerializer


class OrderAPIView(generics.ListAPIView):
    permission_classes = [IsAdminUser]
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class OrderDetailAPIView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsBuyerAPIView]


class CommentAPIView(generics.CreateAPIView):
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    serializer_class = CommentSerilizer

    def perform_create(self,serializer):
        serializer.save(user=self.request.user)