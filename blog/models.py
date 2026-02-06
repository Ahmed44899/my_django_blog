from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse

    
class Post(models.Model):
    title = models.CharField(max_length=50)
    content = models.TextField(max_length= 400)
    date = models.DateTimeField(default= timezone.now)
    author = models.ForeignKey(User, on_delete= models.CASCADE, related_name= 'posts' ) # on delete of user
    #one(user) to many(posts) relation, related name de 3shan a2dr anady 3leha 3n tre2 l User object

    def __str__(self):  # bt5li kman fl html yzhr l title bs lw 3mlt objects.all()
        return self.title
    
    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs = {'pk': self.pk}) #b2olo rg3 l url dh ll template dh eli l  pk = post.pk 
    #3shan aktbo fl url tag