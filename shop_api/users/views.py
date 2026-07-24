import random

from django.contrib.auth import authenticate, get_user_model
from drf_yasg.utils import swagger_auto_schema
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import ConfirmationCode
from .serializers import (
    AuthValidateSerializer,
    ConfirmationSerializer,
    RegisterValidateSerializer,
)

User = get_user_model()


def _generate_code():
    """6-значный случайный код подтверждения"""
    return f"{random.randint(0, 999999):06d}"


@swagger_auto_schema(method='post', request_body=RegisterValidateSerializer)
@api_view(['POST'])
def register_api_view(request):
    serializer = RegisterValidateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    email = serializer.validated_data['email']
    password = serializer.validated_data['password']
    phone_number = serializer.validated_data.get('phone_number', '')

    user = User.objects.create_user(
        email=email,
        password=password,
        phone_number=phone_number,
    )

    ConfirmationCode.objects.create(user=user, code=_generate_code())

    return Response(
        data={
            'message': 'Регистрация прошла успешно. Код подтверждения отправлен.',
            'user_id': user.id,
        },
        status=status.HTTP_201_CREATED,
    )


@swagger_auto_schema(method='post', request_body=AuthValidateSerializer)
@api_view(['POST'])
def login_api_view(request):
    serializer = AuthValidateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    email = serializer.validated_data['email']
    password = serializer.validated_data['password']

    # USERNAME_FIELD у CustomUser — email, поэтому передаём его как именованный kwarg
    user = authenticate(request, email=email, password=password)

    if user is None:
        return Response(
            data={'error': 'Неверный email/пароль, либо аккаунт ещё не подтверждён'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    token, _ = Token.objects.get_or_create(user=user)
    return Response(data={'token': token.key})


@swagger_auto_schema(method='post', request_body=ConfirmationSerializer)
@api_view(['POST'])
def confirm_user_api_view(request):
    serializer = ConfirmationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user = serializer.validated_data['user']

    if user.is_active:
        return Response(data={'message': 'Пользователь уже подтверждён'})

    user.is_active = True
    user.save()

    ConfirmationCode.objects.filter(user=user).delete()

    return Response(data={'message': 'Пользователь успешно подтверждён'})