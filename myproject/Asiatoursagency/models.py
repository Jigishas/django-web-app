from django.db import models

# Create your models here.
class Tour(models.Model):
    origin_country=models.CharField( max_length=50)
    destination_country=models.models.IntegerField()
    number_of_nights=models.CharField(max_length=50)
    price=models.models.IntegerField()