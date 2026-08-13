from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    message = "Afsuski, faqatgina retsept muallifi bu amalni bajara oladi."

    def has_object_permission(self, request, view, obj):
        return obj.egasi == request.user
