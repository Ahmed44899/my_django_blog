from django.db.models.signals import post_save #when a user is saved send signal(b3d l save fl database)
from django.contrib.auth.models import User # 3shan hwa eli ba3t l signal (y3ny 3yz lama yt3ml user yb3t signal)
from django.dispatch import receiver #function btst2bl l signal bta3 l post_save eli l user b3tha
from .models import Profile

@receiver(post_save, sender = User)
def create_profile(sender, instance, created, **kwargs):#**kwargs de 3shan t5li l function ta5od ay 3dd arguments
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender = User)
def save_profile(sender, instance, **kwargs):#**kwargs de 3shan t5li l function ta5od ay 3dd arguments
    instance.profile.save()