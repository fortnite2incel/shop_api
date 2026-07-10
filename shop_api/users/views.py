from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ConfirmUserSerializer, LoginSerializer, RegisterSerializer


@api_view(['POST'])
def register_api_view(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
 
    return Response(
        data={
            'message': 'Регистрация прошла успешно. Код подтверждения отправлен.',
            'username': user.username,
        },
        status=status.HTTP_201_CREATED,
    )

 
@api_view(['POST'])
def login_api_view(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
 
    token, _ = Token.objects.get_or_create(user=user)
    return Response(data={'token': token.key})
 
 
@api_view(['POST'])
def confirm_user_api_view(request):
    serializer = ConfirmUserSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
 
    user = serializer.validated_data['user']
    confirmation = serializer.validated_data['confirmation']
 
    user.is_active = True
    user.save()
    confirmation.delete()
 
    return Response(data={'message': 'Пользователь успешно подтверждён'})
 
