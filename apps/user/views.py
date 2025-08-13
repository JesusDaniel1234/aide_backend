from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import viewsets, permissions
from rest_framework import status
from .models import UserAccount
from .serializers import UserCreateSerializer


# Create your views here.
class UserViewSet(viewsets.ModelViewSet):
    queryset = UserAccount.objects.all()
    serializer_class = UserCreateSerializer
    # permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=["post"])
    def update_modal_status(self, request, pk=None):
        print(request.data)
        user = self.get_object()
        if user:
            user.has_seen_welcome_modal = True
            user.save()
            return Response({ "status": "updated" }, status=status.HTTP_200_OK)
        return Response({ "error": "Usuario no encontrado." }, status=status.HTTP_404_NOT_FOUND)
