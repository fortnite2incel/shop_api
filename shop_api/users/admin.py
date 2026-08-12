from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from users.models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ["id", "email", "is_active", "is_staff"]
    list_editable = ["is_active"]
    ordering = ("email",)
    search_fields = ["email"]

    fieldsets = (
        ("Naruto", {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("is_active", "is_staff", "last_login")}),
    )

from django.contrib.auth.forms import AuthenticationForm

class EmailAuthenticationForm(AuthenticationForm):
    username = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'focusable': True}))

admin.site.login_form = EmailAuthenticationForm
