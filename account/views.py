from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework import authentication,permissions
from rest_framework_simplejwt.authentication import JWTAuthentication

from account.seriailzers import UserSerializer
from account.models import User
from account.models import EmployeeProfile
from account.seriailzers import EmployeeProfileSerilizer
from account.models import JobSeekerProfile
from account.seriailzers import JobSeekerSerializer
from account.permission import IsOwner

class EmployeeRegisterView(APIView):

    def post(self,request):

        form_data = request.data

        serializer = UserSerializer(data=form_data)

        if serializer.is_valid():

            cleaned_data = serializer.validated_data

            insatnce = User.objects.create_user(**cleaned_data,role="employer")

            serializer = UserSerializer(insatnce)

            return Response(data=serializer.data,
                            status=status.HTTP_201_CREATED)

        return Response(data=serializer.errors,
                        status=status.HTTP_400_BAD_REQUEST)

# class JobseekerRegisterView(APIView):

class JobSeekerRegisterView(APIView):

    def post(self,request):

        form_data = request.data

        serializer = UserSerializer(data=form_data)

        if serializer.is_valid():

            cleaned_data = serializer.validated_data

            instance = User.objects.create_user(**cleaned_data,role="job_seeker")

            serializer = UserSerializer(instance)

            return Response(data=serializer.data,
                            status=status.HTTP_201_CREATED)

        return Response(data=serializer.errors,
                        status=status.HTTP_400_BAD_REQUEST)

class EmployeeProfileUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsOwner]

    def put(self,request):

       form_data = request.data

       employee_object = EmployeeProfile.objects.get(employee=request.user)

       serializer = EmployeeProfileSerilizer(data=form_data,instance=employee_object)

       if serializer.is_valid():

           serializer.save()

           return Response(data=serializer.data,
                           status=status.HTTP_201_CREATED)
       
       return Response(data=serializer.errors,
                       status=status.HTTP_400_BAD_REQUEST)


    

class JobSeekerProfileUpdateView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsOwner]

    def put(self,request):

       form_data = request.data

       job_seeker_ob = JobSeekerProfile.objects.get(job_seeker=request.user)

       serializer = JobSeekerSerializer(data=form_data,instance=job_seeker_ob)

       if serializer.is_valid():

           serializer.save()

           return Response(data=serializer.data,
                           status=status.HTTP_201_CREATED)
       
       return Response(data=serializer.errors,
                       status=status.HTTP_400_BAD_REQUEST)


    