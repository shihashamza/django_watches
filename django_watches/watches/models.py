from django.db import models

# Create your models here
# models module
# module call its class model

class watch(models.Model):
    watch_image=models.ImageField(upload_to='watches')
    watch_name=models.CharField(max_length=250)
    watch_prize=models.DecimalField(max_digits=10,decimal_places=2) 