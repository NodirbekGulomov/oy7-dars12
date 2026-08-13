# from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import (
    CreateAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiExample,
    OpenApiParameter,
)
from drf_spectacular.types import OpenApiTypes

from core.models import Retsept
from core.permissions import IsOwner
from core.serializers import RegisterSerializer, RetseptSerializer


# Create your views here.
@extend_schema(
    summary="User register",
    description="Userni register qilish uchun api",
    tags=["Auth"],
    auth=[],
)
class RegisterView(CreateAPIView):
    serializer_class = RegisterSerializer


@extend_schema(
    summary="User login",
    description="User login qilish uchun api",
    tags=["Auth"],
    auth=[],
)
class UserLoginView(TokenObtainPairView):
    pass


@extend_schema(
    summary="User refresh token",
    description="User tokenni refresh qilish uchun api",
    tags=["Auth"],
)
class UserTokenRefreshView(TokenRefreshView):
    pass


@extend_schema_view(
    post=extend_schema(
        summary="Retsept yaratish",
        description="Retsept yaratish uchun api",
        tags=["Retseptlar"],
        examples=[
            OpenApiExample(
                "Success case",
                description="Retseptni muvaffaqiatli qoshish uchun body sample",
                value={
                    "sarlavha": "Ret",
                    "masalliqlar": "dsa;lfkj",
                    "pishirish_vaqti": 15,
                    "qiyinlik_darajasi": "oson",
                },
            )
        ],
    ),
    get=extend_schema(
        summary="Retseptlarni olish",
        description="Retsept olish uchun api",
        tags=["Retseptlar"],
        parameters=[
            OpenApiParameter(
                name="qiyinlik_darajasi",
                description="Qiyinlik darajasi boyicha filterlash",
                required=False,
                type=OpenApiTypes.STR,
            ),
            OpenApiParameter(
                name="maksimal_vaqt",
                description="Maksimal vaqt boyicha filterlash",
                required=False,
                type=OpenApiTypes.INT,
            ),
        ],
    ),
)
class RetseptListCreateAPIView(ListCreateAPIView):
    serializer_class = RetseptSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Retsept.objects.filter(egasi=self.request.user)

        qiyinlik_darajasi = self.request.query_params.get("qiyinlik_darajasi")
        maksimal_vaqt = self.request.query_params.get("maksimal_vaqt")

        if qiyinlik_darajasi:
            queryset = queryset.filter(qiyinlik_darajasi=qiyinlik_darajasi)
        if qiyinlik_darajasi:
            queryset = queryset.filter(pishirish_vaqti__lte=maksimal_vaqt)

        return queryset

    def perform_create(self, serializer):
        serializer.save(egasi=self.request.user)


@extend_schema_view(
    get=extend_schema(
        summary="Retseptlarni olish",
        description="Retsept olish uchun api",
        tags=["Retseptlar"],
        parameters=[
            OpenApiParameter(
                name="qiyinlik_darajasi",
                description="Qiyinlik darajasi boyicha filterlash",
                required=False,
                type=OpenApiTypes.STR,
            ),
            OpenApiParameter(
                name="maksimal_vaqt",
                description="Maksimal vaqt boyicha filterlash",
                required=False,
                type=OpenApiTypes.INT,
            ),
        ],
    ),
    put=extend_schema(
        summary="Retsept yangilash",
        description="Retsept yangilash uchun api",
        tags=["Retseptlar"],
        examples=[
            OpenApiExample(
                "Success case",
                description="Retseptni muvaffaqiatli qoshish uchun body sample",
                value={
                    "sarlavha": "Ret",
                    "masalliqlar": "dsa;lfkj",
                    "pishirish_vaqti": 15,
                    "qiyinlik_darajasi": "oson",
                },
            )
        ],
    ),
)
class RetseptRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Retsept.objects.all()
    serializer_class = RetseptSerializer
    permission_classes = [IsAuthenticated, IsOwner]
