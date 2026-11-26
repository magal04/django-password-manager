from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class PasswordEntry(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    website = models.CharField(max_length=255)
    username = models.CharField(max_length=255)
    encrypted_password = models.TextField()
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.website