from django.urls import path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)


from core import views

urlpatterns = [
    path("api/schema", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/schema/swagger-ui",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/schema/redoc",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
    path("api/register", views.RegisterView.as_view(), name="register"),
    path("api/login", views.UserLoginView.as_view(), name="token_obtain_pair"),
    path(
        "api/token/refresh", views.UserTokenRefreshView.as_view(), name="token_refresh"
    ),
    path("api/retseptlar", views.RetseptListCreateAPIView.as_view(), name="retseptlar"),
    path(
        "api/retseptlar/<int:pk>",
        views.RetseptRetrieveUpdateDestroyAPIView.as_view(),
        name="retsept",
    ),
]
