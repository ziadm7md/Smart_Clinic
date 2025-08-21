
from django.db import models
from django.contrib.auth.models import User
class Patient(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    age = models.PositiveIntegerField()
    GENDER_CHOICE = [('M','Male'),('F','Female'),('0','Other')]
    gender = models.CharField(max_length=1,choices=GENDER_CHOICE)
    phone = models.CharField(max_length=15, blank=True)
    medical_history =models.TextField()

    def __str__(self):
        return f"{self.user.username} ' s profile"
    