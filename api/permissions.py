from rest_framework import permissions


class IsBuyerAPIView(permissions.BasePermission):
    def has_object_permission(self,request,view,obj):
        return obj.buyer == request.user