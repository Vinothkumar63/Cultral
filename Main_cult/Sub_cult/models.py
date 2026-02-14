# core/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('staff', 'Staff'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    REQUIRED_FIELDS = []

    def is_student(self):
        return self.role == 'student'

    def is_staff_member(self):
        return self.role == 'staff'

    def is_admin(self):
        return self.role == 'admin'
class College(models.Model):
    name = models.CharField(max_length=128, unique=True)

class StudentProfile(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE)
    college = models.ForeignKey('College', on_delete=models.CASCADE)
    register_no = models.CharField(max_length=32, unique=True)

class StaffProfile(models.Model):
    user = models.OneToOneField('User', on_delete=models.CASCADE)
    college = models.ForeignKey('College', on_delete=models.CASCADE)

class Event(models.Model):
    title = models.CharField(max_length=256)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=128)
    poster = models.ImageField(upload_to='posters/')
    created_by = models.ForeignKey('StaffProfile', on_delete=models.CASCADE)
    seat_limit = models.PositiveIntegerField(default=0)

class Registration(models.Model):
    event = models.ForeignKey('Event', on_delete=models.CASCADE)
    student = models.ForeignKey('StudentProfile', on_delete=models.CASCADE)
    registered_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('event', 'student')]
