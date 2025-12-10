from django.db import models

def user_photo_path(instance, filename):
    return f'photos/{instance.role}/{filename}'

class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('agent', 'Agent'),
        ('customer', 'Customer'),
    )

    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    )

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)

    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.TextField()

    password = models.CharField(max_length=100)

    photo = models.ImageField(
        upload_to=user_photo_path,
        blank=True,
        null=True,
        default='photos/default.png'
    )

    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return self.email
