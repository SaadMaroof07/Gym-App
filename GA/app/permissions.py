from rest_framework.permissions import BasePermission, SAFE_METHODS
from rest_framework.exceptions import PermissionDenied

# class IsTrainer_or_ReadOnly(BasePermission):

#     def has_permission(self, request, view):
#         if request.method in SAFE_METHODS:
#             return True
        
#         return request.user.is_authenticated and request.user.role=='Trainer'
    
#     def has_object_permission(self, request, view, obj):
#         if request.method in SAFE_METHODS:
#             return True
#         return obj.trainer==request.user


class OnlyAdminCanCreateTrainer(BasePermission):
        """
        Sirf Admin trainer bana sakta hai.
        Baaki sab user normal member bana sakte hain.
        """
        def has_permission(self, request, view):
        # Agar koi trainer create kar raha hai
            if request.data.get('role') == 'Trainer':
            # Sirf admin allowed hai
                if not (request.user.is_authenticated and request.user.role == 'Admin'):
                    raise PermissionDenied("Only admin can create a trainer.")
        
            return True
    

class IsTrainer_or_ReadOnly(BasePermission):
    """
    Sirf trainers create/update/delete kar sakte hain.
    Members/Admins sirf read kar sakte hain.
    """

    def has_permission(self, request, view):
        # Read requests (GET, HEAD, OPTIONS) allowed for everyone
        if request.method in SAFE_METHODS:
            return True

        # Agar user trainer nahi hai
        if not (request.user.is_authenticated and request.user.role == 'Trainer'):
            raise PermissionDenied("Only trainers can create or edit plans.")
        
        return True

    def has_object_permission(self, request, view, obj):
        # Read allowed
        if request.method in SAFE_METHODS:
            return True

        # Sirf apne plans edit/delete kar sakta hai
        if obj.trainer != request.user:
            raise PermissionDenied("You can only modify your own plans.")
        
        return True
    

class IsTrainer_or_ReadOnly_ForExercise(BasePermission):
    """
    Sirf trainers exercise add/update/delete kar sakte hain.
    Members/Admins sirf read kar sakte hain.
    """

    def has_permission(self, request, view):
        # GET, HEAD, OPTIONS allowed for everyone
        if request.method in SAFE_METHODS:
            return True

        # Write requests ke liye user trainer hona chahiye
        if not (request.user.is_authenticated and request.user.role == 'Trainer'):
            raise PermissionDenied("Only trainers can create or edit exercises.")
        
        return True

    def has_object_permission(self, request, view, obj):
        # Read allowed for everyone
        if request.method in SAFE_METHODS:
            return True

        # Sirf wahi trainer apni exercise edit/delete kar sakta hai
        if obj.workout_plan.trainer != request.user:
            raise PermissionDenied("You can only modify exercises in your own workout plans.")
        
        return True
    

class IsTrainer_or_ReadOnly_ForDiet(BasePermission):
    """
    Trainer hi create/update/delete kar sakta hai.
    Member sirf read kar sakta hai.
    """

    def has_permission(self, request, view):
        # Read requests allowed for all
        if request.method in SAFE_METHODS:
            return True
        
        # Write requests ke liye trainer hona chahiye
        if not (request.user.is_authenticated and request.user.role == 'Trainer'):
            raise PermissionDenied("Only trainers can create or modify diet plans.")
        
        return True

    def has_object_permission(self, request, view, obj):
        # Read allowed
        if request.method in SAFE_METHODS:
            return True
        
        # Sirf wahi trainer apne plans modify kar sakta hai
        if obj.trainer != request.user:
            raise PermissionDenied("You can only modify or delete your own diet plans.")
        
        return True
    

class IsAdmin_or_ReadOnly_ForAttendance(BasePermission):
    """
    Sirf Admin create/update/delete kar sakta hai.
    Trainer aur Member sirf read (GET) kar sakte hain.
    """

    def has_permission(self, request, view):
        # GET allowed for everyone
        if request.method in SAFE_METHODS:
            return True

        # POST, PUT, DELETE only for admin
        if not (request.user.is_authenticated and request.user.role == 'Admin'):
            raise PermissionDenied("Only admin can modify attendance records.")

        return True
    

class IsAdminOrMemberForMembership(BasePermission):
    """
    Admin sab kuch kar sakta hai.
    Member sirf apni membership dekh/buy kar sakta hai.
    """

    def has_permission(self, request, view):
        # Read requests allowed for authenticated users only
        if not request.user.is_authenticated:
            raise PermissionDenied("Authentication required.")

        # Admin har kaam kar sakta hai
        if request.user.role == 'Admin':
            return True

        # Member sirf read aur create (buy) kar sakta hai
        if request.user.role == 'Member':
            if request.method in SAFE_METHODS or request.method == 'POST':
                return True
            raise PermissionDenied("Members cannot update or delete memberships.")

        # Baaki roles (Trainer etc.)
        raise PermissionDenied("You are not allowed to access memberships.")

    def has_object_permission(self, request, view, obj):
        # Admin har object pe kaam kar sakta hai
        if request.user.role == 'Admin':
            return True

        # Member sirf apni membership dekh sakta hai
        if request.user.role == 'Member' and obj.member == request.user:
            return True

        raise PermissionDenied("You can only view your own membership.")    



class IsAdminOrMemberForProgress(BasePermission):
    """
    Admin sab progress dekh/edit kar sakta hai.
    Member sirf apni progress dekh aur add kar sakta hai.
    """

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            raise PermissionDenied("Authentication required.")

        # Admin → full access
        if request.user.role == 'Admin':
            return True

        # Member → sirf read aur create kar sakta
        if request.user.role == 'Member':
            if request.method in SAFE_METHODS or request.method == 'POST':
                return True
            raise PermissionDenied("Members cannot edit or delete progress.")

        raise PermissionDenied("You are not allowed to access progress records.")

    def has_object_permission(self, request, view, obj):
        # Admin har object access kar sakta hai
        if request.user.role == 'Admin':
            return True

        # Member sirf apna record dekh sakta hai
        if request.user.role == 'Member' and obj.member == request.user:
            return True

        raise PermissionDenied("You can only view your own progress.")
