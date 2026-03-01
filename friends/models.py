from django.db import models

# Create your models here.
class Friend(models.Model):
    name = models.CharField(max_length= 120)
    occupation = models.CharField(max_length= 300, null = True , blank= True)
    posting = models.CharField(max_length= 1000 , null= True ,blank= True)
    number = models.CharField(max_length= 15, blank=True, null= True)