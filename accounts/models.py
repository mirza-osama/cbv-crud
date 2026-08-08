from django.db import models
from django.contrib.auth.models import User
# Create your models here.



class TeacherProfile(models.Model):
    
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    
    image = models.ImageField(

        upload_to="teachers/",

        default="teachers/default.png"

    )

    phone = models.CharField(

        max_length=15,

        blank=True

    )

    dob = models.DateField(

        null=True,

        blank=True

    )

    address = models.TextField(

        blank=True

    )

    city = models.CharField(

        max_length=100,

        blank=True

    )

    state = models.CharField(

        max_length=100,

        blank=True

    )

    country = models.CharField(

        max_length=100,

        blank=True

    )

    def __str__(self):

        return self.user.username
