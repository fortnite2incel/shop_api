
from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers
 
from .models import ConfirmationCode
 
User = get_user_model()
 
 
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True, min_length=8)
 
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'password_confirm']
 
    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('Пользователь с таким именем уже существует')
        return value
 
    def validate_email(self, value):
        if value and User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Пользователь с таким email уже существует')
        return value
 
    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({'password_confirm': 'Пароли не совпадают'})
        return attrs
 
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
 
        user = User(**validated_data)
        user.set_password(password)
        user.is_active = False  
        user.save()
 
        ConfirmationCode.objects.create(user=user)
        return user
 
 
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
 
    def validate(self, attrs):
        user = authenticate(username=attrs['username'], password=attrs['password'])
        if not user:
            raise serializers.ValidationError('Неверный логин или пароль')
        if not user.is_active:
            raise serializers.ValidationError(
                'Аккаунт не подтверждён. Введите код подтверждения на /api/v1/users/confirm/'
            )
        attrs['user'] = user
        return attrs
 
 
class ConfirmUserSerializer(serializers.Serializer):
    username = serializers.CharField()
    code = serializers.CharField(max_length=6, min_length=6)
 
    def validate(self, attrs):
        try:
            user = User.objects.get(username=attrs['username'])
        except User.DoesNotExist:
            raise serializers.ValidationError('Пользователь не найден')
 
        if user.is_active:
            raise serializers.ValidationError('Пользователь уже подтверждён')
 
        try:
            confirmation = user.confirmation_code
        except ConfirmationCode.DoesNotExist:
            raise serializers.ValidationError('Код подтверждения не найден, запросите регистрацию заново')
 
        if confirmation.code != attrs['code']:
            raise serializers.ValidationError('Неверный код подтверждения')
 
        attrs['user'] = user
        attrs['confirmation'] = confirmation
        return attrs
 
