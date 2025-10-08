from django.db import models

# Create your models here.
class Testtable(models.Model):
    name = models.CharField(max_length=50)
