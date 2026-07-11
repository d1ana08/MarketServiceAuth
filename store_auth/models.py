from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MaxValueValidator(60), MinValueValidator(16)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_CHOICES = (
    ('owner', 'owner'),
    ('client', 'client')
    )
    status = models.CharField(choices=STATUS_CHOICES, max_length=16, default='client')
    data_registered = models.DateField(auto_now_add=True)
