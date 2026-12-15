from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        if request.user.role == "employer":
            return obj.employee == request.user

        elif request.user.role == "job_seeker":
            return obj.job_seeker == request.user

        return False