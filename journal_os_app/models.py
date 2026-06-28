from django.db import models
import datetime


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(default=datetime.datetime.now)
    updated_at = models.DateTimeField(default=datetime.datetime.now)

    class Meta:
        abstract = True

class Category(TimeStampedModel):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    

class PhysicalEntry(models.Model):
    is_processed = models.BooleanField(default=False)


class Entry(TimeStampedModel):
    physical_entry = models.ForeignKey(PhysicalEntry, on_delete=models.SET_NULL, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    body = models.TextField()
    time_stamp = models.DateTimeField()

    def __str__(self):
        return f'{self.title} ({self.time_stamp})'
    

class MediaFile(models.Model):
    Entry = models.ForeignKey(Entry, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='media/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title