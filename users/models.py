from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from PIL import Image
# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete= models.CASCADE)
    image = models.ImageField(default = 'photos/default.PNG', upload_to= 'photos/%y/%m/%d')

    def __str__(self):
        return f'{self.user.username} Profile'
    
    def save(self,*args, **kwargs):
        super().save(*args,**kwargs)     #by5li l model y save ay 7aga ablaha l awl ISA
        img = Image.open(self.image.path)
        if img.height > 300 or img.width > 300:
            output_size = (300,300) #width and height, b2llhom 3shan l user lw uploaded sora kbera
            img.thumbnail(output_size)
            img.save(self.image.path) #lazm aktb l path eli h7fz feh l image l gdeda l mosa8ara


# class Login(models.Model):
#     username =  models.CharField(max_length=50)
#     password = models.CharField(max_length=50)
#     email = models.EmailField(max_length=254)

# class Post(models.Model):
#     title = models.CharField(max_length=50)
#     content = models.TextField(max_length= 400)
#     date = models.DateTimeField(default= timezone.now)
#     author = models.ForeignKey(User, on_delete= models.CASCADE ) # on delete of user

#     def __str__(self):  # bt5li kman fl html yzhr l title bs lw 3mlt objects.all()
#         return self.title