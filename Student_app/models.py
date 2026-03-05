from django.db import models

class StudentDB(models.Model):
    Student_id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100, null=True, blank=True)
    Age = models.IntegerField(null=True, blank=True)
    Course = models.CharField(max_length=100, null=True, blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True)
    Phone = models.IntegerField(null=True, blank=True)

class Contacts(models.Model):

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)
