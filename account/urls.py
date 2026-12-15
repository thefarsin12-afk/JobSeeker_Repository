from django.urls import path

from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

from account.views import EmployeeRegisterView
from account.views import EmployeeProfileUpdateView
from account.views import JobSeekerRegisterView
from account.views import JobSeekerProfileUpdateView

urlpatterns = [

    path('employee/',EmployeeRegisterView.as_view()),

    path('employee/login/',ObtainAuthToken.as_view()),

    path('employee/profile/',EmployeeProfileUpdateView.as_view()),

    path('jobseeker/',JobSeekerRegisterView.as_view()),

    path('jobseeker/login/',TokenObtainPairView.as_view()),

    path('jobseeker/profile/',JobSeekerProfileUpdateView.as_view()),

    path('jobseeker/login/refresh/',TokenRefreshView.as_view()),
    
]