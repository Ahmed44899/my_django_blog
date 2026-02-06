from django.db import models

class Login(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)

    def __str__ (self):
        return self.username

class Female(models.Model):
    female_name = models.CharField(max_length=50, null=True, blank = True)

    def __str__(self):
        return self.female_name

class Male(models.Model):
    male_name = models.CharField(max_length=50, null=True, blank = True)
    match = models.OneToOneField(Female, on_delete= models.CASCADE) # kda yms7 l partner lw dh etms7,
    #feh option tany esmo protect
    def __str__(self):
        return self.male_name
    



class Car(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=20,decimal_places=2)

    def __str__(self):
        return self.name

class User(models.Model):
    name = models.CharField(max_length=50)
    age = models.DecimalField(max_digits=20,decimal_places=2)
    cart = models.ForeignKey(Car, on_delete=models.CASCADE, null = True) #one to many relation(user to )

    def __str__(self):
        return self.name




class Video(models.Model):
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title
    
class Watcher(models.Model):
    name = models.CharField(max_length=50)
    Video = models.ManyToManyField(Video,null=True)

    def __str__(self):
        return self.name