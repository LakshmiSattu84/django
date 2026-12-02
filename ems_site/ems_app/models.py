from django.db import models

# Create your models here.

class Employee(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    email_id = models.EmailField(max_length=250, unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, default='M')
    address = models.TextField()
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    dob = models.DateField()
    date_joined = models.DateField()
    jobs = models.ManyToManyField('Job', related_name='employees', blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Job(models.Model):
    name = models.CharField(max_length=250)
    

    def __str__(self):
        return self.name
    
    