from django.db import models

# Create your models here.
class Entry(models.Model):
    name = models.CharField(max_length=100)

class AuditLog(models.Model):
    message = models.CharField(max_length=255)