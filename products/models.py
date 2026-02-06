from django.db import models
#from django.utils import timezone
from datetime import datetime

class Product(models.Model): #consider class as table in the database
    categories = [ #b3ml list gwaha tupples, kol tupple gwa 2 values, w7da ll admin panel w w7da ll database
        ('apple','apple'),
        ('samsung','samsung')
    ]
    name = models.CharField(max_length=50, verbose_name= 'title')
    content = models.TextField(null = True, blank = True)
    price = models.DecimalField(max_digits=8,decimal_places=2)
    image = models.ImageField(upload_to= 'photos/%y/%m/%d',default='photos\26\01\08\download.jfif')#3shan l website myhngsh w ywsl bsor3a ll swr ISA
    active = models.BooleanField(default=True) #l product dh available wla la
    category = models.CharField(max_length=50, null= True, blank= True, choices = categories)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Mobile Phone' #esm l product
        ordering = ['-name'] #trteb l products 7sb eh?, l '-' bt5ly l trteb reversed

class Test_Product(models.Model):
    name = models.CharField(max_length=50)
    date = models.DateField(default=datetime.now)
    time = models.TimeField(null=True)
    created = models.DateTimeField(null=True)