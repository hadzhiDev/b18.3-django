from rest_framework.response import Response
from rest_framework.decorators import permission_classes, api_view
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated, AllowAny

from accounts.models import User
from .serializers import LoginSerializer, RegisterSerializer, ProfileSerializer, ChangePasswordSerializer


@api_view(["POST"])
@permission_classes([AllowAny])
def custom_login(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    return Response(serializer.validated_data)
    

@api_view(["POST"])
@permission_classes([AllowAny])
def custom_register(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PUT", "PATCH"])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user
    if request.method == "GET":
        serializer = ProfileSerializer(user)
        return Response(serializer.data)
    
    if request.method in ["PUT", "PATCH"]:
    # if request.method == "PUT" or request.method == "PATCH":
        serializer = ProfileSerializer(user, request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def change_password(request):
    serializer = ChangePasswordSerializer(data=request.data, context={"request": request})
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({"detail": "Пароль успешно изменен."})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout(request):
    user: User = request.user
    token = Token.objects.filter(user=user)
    token.delete()
    return Response(
        {
            "detail": "Вы успешно вышли из системы."
        }, 
        status=status.HTTP_200_OK
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def deactivate(request):
    user: User = request.user
    user.is_active = False
    user.save()
    return Response(
        {
            "detail": "Вы успешно вышли из системы и деактивировали свою учетную запись."
        }, 
        status=status.HTTP_200_OK
    )