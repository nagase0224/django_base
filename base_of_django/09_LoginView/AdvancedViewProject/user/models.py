import uuid

from django.contrib.auth.models import User
from django.db import models


# Create your models here.
class PasswordResetToken(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="password_reset_token",
    )
    token = models.UUIDField(default=uuid.uuid4)
    used = models.BooleanField(default=False)
