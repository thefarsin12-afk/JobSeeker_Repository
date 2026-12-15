from django.db import models

from django.contrib.auth.models import AbstractUser

from django.db.models.signals import post_save

class User(AbstractUser):

    phone = models.CharField(max_length=15,unique=True)

    ROLE_CHOICES = (

        ("employer","Employer"),
        ("job_seeker","Job Seeker"),
    )

    role = models.CharField(max_length=20,
                            choices=ROLE_CHOICES,
                            default="job_seeker")

class EmployeeProfile(models.Model):
    
        date_of_birth = models.DateField(null=True,blank=True)
        
        bio = models.TextField(null=True,blank=True)
    
        GENDER_OPTION = [
            ("male","male"),
            ("female","female"),
        ]
    
        gender = models.CharField(max_length=10,choices=GENDER_OPTION,default='male',null=True)
    
        profile_picture = models.ImageField(upload_to='cover_pics',null=True,blank=True)
    
        employee = models.OneToOneField(User,on_delete=models.CASCADE,related_name='employer')
    
        department = models.CharField(max_length=200,null=True,blank=True)
    
        qualification = models.CharField(max_length=200,null=True)
    
        linkedin_url = models.URLField(null=True)
    
        github_url = models.URLField(null=True)

class JobSeekerProfile(models.Model):
    
        date_of_birth = models.DateField(null=True,blank=True)
        
        bio = models.TextField(null=True,blank=True)
    
        GENDER_OPTION = [
            ("male","male"),
            ("female","female"),
        ]
    
        gender = models.CharField(max_length=10,choices=GENDER_OPTION,default='male',null=True)
    
        profile_picture = models.ImageField(upload_to='cover_pics',null=True,blank=True)
    
        job_seeker = models.OneToOneField(User,on_delete=models.CASCADE,related_name='job_seeker')
    
        department = models.CharField(max_length=200,null=True,blank=True)
    
        qualification = models.CharField(max_length=200,null=True)
    
        linkedin_url = models.URLField(null=True)
    
        github_url = models.URLField(null=True)

def create_profiel(sender,instance,created,*args,**kwargs):

       if created:

            if instance.role == "employer":

                EmployeeProfile.objects.create(employee=instance)

            elif instance.role == "job_seeker":

                  JobSeekerProfile.objects.create(job_seeker=instance)

post_save.connect(create_profiel,sender=User)                  
