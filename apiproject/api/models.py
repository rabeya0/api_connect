from django.db import models
from api.models import *

class StudentModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    age=models.IntegerField(null=True)
    dept=models.CharField(max_length=100, null=True)


class Teachermodel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Patientmodel(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    disease = models.CharField(max_length=200)
    admission_date = models.DateField()

    def __str__(self):
        return self.name

class Doctormodel(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    experience = models.IntegerField()
    salary = models.IntegerField()

    def __str__(self):
        return self.name

class Employeemodel(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    salary = models.IntegerField()
    joining_date = models.DateField()

    def __str__(self):
        return self.name            