from django.db import models

# Create your models here.
class Menu(models.Model):
    dish_category = models.CharField(max_length=100)
    dish_name = models.CharField(max_length=100)
    price = models.IntegerField(max_length=4)
    dish_time = models.TimeField()
    rating = models.DecimalField(max_digits=5, decimal_places=1)
    detail=models.TextField()
    view=models.IntegerField()
    img = models.ImageField(upload_to="item/image")
