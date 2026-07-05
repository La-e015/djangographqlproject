from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class User(AbstractUser):
    first_name = None
    last_name = None
    email = models.CharField(unique=True)

    REQUIRED_FIELDS = ["email"]

    def __str__(self):
        return self.username
