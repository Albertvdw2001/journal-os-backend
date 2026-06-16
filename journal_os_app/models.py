from django.db import models
import datetime

# Create your models here.

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(default=datetime.datetime.now)
    updated_at = models.DateTimeField(default=datetime.datetime.now)

    class Meta:
        abstract = True

class Category(TimeStampedModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Entry(TimeStampedModel):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    body = models.TextField()
    time_stamp = models.DateTimeField()