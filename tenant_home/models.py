from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings  

# Create your models here.
class CustomUser(AbstractUser):
    role_choice=(
        ('hod','hod'),
        ('student','student'),
        ('teacher','teacher'),
    )
    role=models.CharField(default='student',choices=role_choice)
    def __str__(self):
        return self.username

class HOD(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, )
    department = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"HOD: {self.user.username}"
class Student(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE,)
    department = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Student: {self.user.username}"
class Teacher(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE,)
    department = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Teacher: {self.user.username}"
