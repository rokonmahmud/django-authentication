from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

# user model
class UserModel(AbstractUser):
    def __str__(self):
        return self.username
    
