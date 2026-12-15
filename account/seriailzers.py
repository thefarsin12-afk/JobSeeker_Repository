from rest_framework import serializers

from account.models import User
from account.models import EmployeeProfile
from account.models import JobSeekerProfile

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ["username","email","password","phone","role"]

        extra_kwargs = {
            "passwords":{"write_only":True}
        }

class EmployeeProfileSerilizer(serializers.ModelSerializer):

    class Meta:

        model = EmployeeProfile

        fields =  "__all__"

        read_only_fields = ["id","employee"] 

class JobSeekerSerializer(serializers.ModelSerializer):

    class Meta:

        model = JobSeekerProfile

        fields = "__all__"

        read_only_fields = ["id","job_seeker"] 
