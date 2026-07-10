from django.db import models
import random
from django.conf import settings
 
 
def generate_confirmation_code():
    return str(random.randint(100000, 999999))
 
 
class ConfirmationCode(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='confirmation_code',
    )
    code = models.CharField(max_length=6, default=generate_confirmation_code)
    created_at = models.DateTimeField(auto_now_add=True)
 
    def __str__(self):
        return f"{self.user.username} - {self.code}"
 
