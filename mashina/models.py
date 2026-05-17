from django.db import models

# Create your models here.
class Mashina(models.Model):
    title = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    color = models.CharField(max_length=20)
    make = models.CharField(max_length=20)
    created = models.DateTimeField(auto_now_add=True, null=True)
    country = models.CharField(max_length=120)
    
    
    def __str__(self):
        return self.title