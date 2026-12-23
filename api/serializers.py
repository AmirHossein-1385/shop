from rest_framework import serializers
from account.models import ShopUser
from orders.models import Order
from shop.models import Product, ProductFeature, Comment

class ProductFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductFeature
        fields = ['name','value']


class ProductSerializer(serializers.ModelSerializer):
    features = ProductFeatureSerializer(many=True,read_only=True)
    class Meta:
        model = Product
        fields = ['id','name','description','new_price','features']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShopUser
        fields = ['phone','first_name','last_name','is_staff','date_joined']


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShopUser
        fields = ['phone','first_name','last_name','email','password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self,validated_data):
        user = ShopUser.objects.create_user(phone=validated_data['phone'],first_name=validated_data['first_name'],last_name=validated_data['last_name'],email=validated_data['email'],password=validated_data['password'])
        user.set_password(validated_data['password'])
        user.save()
        return user

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = "__all__"


class CommentSerilizer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['user','product','text','rating']
        extra_kwargs = {'user':{'read_only':True}}

