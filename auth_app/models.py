from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16), MaxValueValidator(60)],null=True,blank=True)
    phone_number = PhoneNumberField(null=True,blank=True)
    STATUS_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner'),
    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='client')
    date_register = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.username},{self.status}'
