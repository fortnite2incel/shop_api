from django.contrib.auth import get_user_model
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from .models import ConfirmationCode

User = get_user_model()


class UserBaseSerializer(serializers.Serializer):
    email = serializers.EmailField(help_text='Email пользователя')
    password = serializers.CharField(
        write_only=True,
        style={'input_type': 'password'},
        help_text='Пароль пользователя',
    )


class AuthValidateSerializer(UserBaseSerializer):
    """Сериализатор для логина (email + password)."""
    pass


class RegisterValidateSerializer(UserBaseSerializer):
    """Сериализатор для регистрации нового пользователя."""
    phone_number = serializers.CharField(
        required=False,
        allow_blank=True,
        help_text='Номер телефона (необязателен для обычных пользователей)',
    )

    def validate_email(self, email):
        if User.objects.filter(email=email).exists():
            raise ValidationError('User уже существует!')
        return email


class ConfirmationSerializer(serializers.Serializer):
    user_id = serializers.IntegerField(help_text='ID пользователя')
    code = serializers.CharField(max_length=6, help_text='6-значный код подтверждения')

    def validate(self, attrs):
        user_id = attrs.get('user_id')
        code = attrs.get('code')

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise ValidationError('User не существует!')

        try:
            confirmation_code = ConfirmationCode.objects.get(user=user)
        except ConfirmationCode.DoesNotExist:
            raise ValidationError('Код подтверждения не найден!')

        if confirmation_code.code != code:
            raise ValidationError('Неверный код подтверждения!')

        attrs['user'] = user
        return attrs