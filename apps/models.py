from django.db import models

class student(models.Model):
    sno = models.IntegerField()
    sname = models.CharField(max_length=64)
    ssalary = models.IntegerField()
    saddress = models.CharField(max_length=64)
