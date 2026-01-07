from django.shortcuts import render
from app import models
from rest_framework import viewsets
from app import serializers
from app import permissions
from rest_framework.exceptions import PermissionDenied
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.response import Response
from rest_framework import status



# Create your views here.

class SignUpView(viewsets.ModelViewSet):
    queryset=models.CustomUser.objects.all()
    serializer_class=serializers.CustomUser_Serializer
    permission_classes=[permissions.OnlyAdminCanCreateTrainer]



class Workoutplan_ViewSet(viewsets.ModelViewSet):
    queryset=models.Workout_Plan.objects.all()
    serializer_class=serializers.Workoutplan_Serializer
    permission_classes=[permissions.IsTrainer_or_ReadOnly]

    def perform_create(self, serializer):
        # Automatically set trainer to the logged-in user
        serializer.save(trainer=self.request.user)

    def get_queryset(self):
        user = self.request.user          # Yeh currently logged-in user ko nikalta hai


    # Agar user login hai aur uska role 'Trainer' hai
        if user.is_authenticated and user.role == 'Trainer':
        # Toh us trainer ke hi plans dikhayein (filter karke)
            return models.Workout_Plan.objects.filter(trainer=user)
    
    # Agar user admin ya member hai, toh sab plans dikhayein
        return models.Workout_Plan.objects.all() 


class Exercise_ViewSet(viewsets.ModelViewSet):
    queryset=models.Exercise.objects.all()
    serializer_class=serializers.Exercise_Serializer
    permission_classes=[permissions.IsTrainer_or_ReadOnly_ForExercise]
    filter_backends=[filters.SearchFilter,DjangoFilterBackend]
    filterset_fields=['workout_plan']
    search_fields=['name']

    def perform_create(self, serializer):

        user=self.request.user   # Logged-in user

        workout_plan=serializer.validated_data['workout_plan'] # Exercise jis plan me add ho rahi hai

        if workout_plan.trainer !=user: # Check: kya current user us plan ka trainer hai?
            raise PermissionDenied("You can only add exercises to your own workout plans.")
        
        serializer.save() # Agar sab ok hai, tabhi save karo


class Dietplan_ViewSet(viewsets.ModelViewSet):
    queryset=models.Diet_Plan.objects.all()
    serializer_class=serializers.Dietplan_Serializer
    permission_classes=[permissions.IsTrainer_or_ReadOnly_ForDiet]
    filter_backends=[filters.SearchFilter,DjangoFilterBackend]
    search_fields=['items','calories']
    filterset_fields=['member']

    def perform_create(self, serializer):

        user=self.request.user

        if user.role !='Trainer':
             raise PermissionDenied("Only trainers can create diet plans.")
        
        serializer.save(trainer=user)


    def get_queryset(self):
        """
        Trainer → apne hi plans dekh sakta hai.
        Member → sab plans dekh sakta hai.
        """
        user = self.request.user

        if not user.is_authenticated:
            return models.Diet_Plan.objects.none()  # Anonymous users → kuch nahi

    # Trainer → sirf apne plans
        if user.role == 'Trainer':
            return models.Diet_Plan.objects.filter(trainer=user)

    # Member/Admin → sab plans
        return models.Diet_Plan.objects.all()
    
    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return Response({"message": "Diet plan created successfully!","data": response.data},status=status.HTTP_201_CREATED)
    

class Attendance_ViewSet(viewsets.ModelViewSet):
    queryset=models.Attendance.objects.all()
    serializer_class=serializers.Attendance_Serializer
    permission_classes=[permissions.IsAdmin_or_ReadOnly_ForAttendance]
    filter_backends=[DjangoFilterBackend]
    filterset_fields = ['date','status'] 


    def get_queryset(self):
        """
        Admin → sab attendance dekh sakta hai.
        Trainer/Member → sirf apni related attendance dekh sakte hain.
        """
        user = self.request.user

        if not user.is_authenticated:
            return models.Attendance.objects.none()

        if user.role == 'Admin':
            return models.Attendance.objects.all()

        if user.role == 'Member':
            # Sirf apni attendance dekh sakta hai
            return models.Attendance.objects.filter(member=user)

        return models.Attendance.objects.none()
    

class Membership_ViewSet(viewsets.ModelViewSet):
    queryset=models.Membership.objects.all()
    serializer_class=serializers.Membership_Serializer    
    permission_classes=[permissions.IsAdminOrMemberForMembership] 
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['plan_type', 'start_date', 'end_date']
    search_fields = ['plan_type']


    def perform_create(self, serializer):
        user = self.request.user

        # Sirf member hi apni membership buy kar sakta hai
        if user.role != 'Member':
            raise PermissionDenied("Only members can buy memberships.")

        serializer.save(member=user)

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return models.Membership.objects.none()

        # Admin → sab memberships
        if user.role == 'Admin':
            return models.Membership.objects.all()

        # Member → sirf apni
        if user.role == 'Member':
            return models.Membership.objects.filter(member=user)

        return models.Membership.objects.none()  
    

class Progress_ViewSet(viewsets.ModelViewSet):
    queryset=models.Progress.objects.all()
    serializer_class=serializers.Progress_Serializer
    permission_classes=[permissions.IsAdminOrMemberForProgress]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['date', 'weight']
    search_fields = ['member__username']

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return models.Progress.objects.none()

        if user.role == 'Admin':
            return models.Progress.objects.all()

        if user.role == 'Member':
            return models.Progress.objects.filter(member=user)

        return models.Progress.objects.none()

    def perform_create(self, serializer):
        user = self.request.user

        if user.role != 'Member':
            raise PermissionDenied("Only members can add their progress.")

        serializer.save(member=user)


    




    

    


        
  
    
            