from django.db import models

from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    phone = models.CharField(max_length=15,unique=True)

    ROLE_CHOICES = (

        ("employer","Employer"),
        ("job_seeker","Job Seeker"),
    )

    role = models.CharField(max_length=20,
                            choices=ROLE_CHOICES,
                            default="job_seeker")