
from rest_framework.routers import DefaultRouter
from .views import UserViewSet

routes = DefaultRouter()

routes.register("", UserViewSet, basename="users")

urlpatterns = routes.urls