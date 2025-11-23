from django.db import models


class Event(models.Model):
    event = models.CharField(max_length=40)
    description = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=40)











