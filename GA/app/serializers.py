from rest_framework import serializers
from app import models

class CustomUser_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.CustomUser
        fields=['id','username', 'password','email', 'role', 'address','phone_number', ]

        extra_kwargs = {
            'password': {'write_only': True}   
        }
        
    def create(self,validated_data):
        password=validated_data.pop('password',None)
        user=self.Meta.model(**validated_data)
        if password:
            user.set_password(password)
            user.save()
        return user
        
    def update(self, instance, validated_data):
        password=validated_data.pop('password',None)

        for attr,value in validated_data.items():
            setattr(instance,attr,value)

        if password:
            instance.set_password(password)
        instance.save()
        return instance
    

class Workoutplan_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Workout_Plan
        fields=['id','trainer','title', 'goal']
        read_only_fields=['trainer'] 


class Exercise_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Exercise
        fields=['workout_plan','name', 'sets', 'reps', 'rest_time']


class Dietplan_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Diet_Plan
        fields=['id','trainer', 'member', 'meal_time', 'items', 'calories']
        read_only_fields = ['trainer']  


class Attendance_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Attendance
        fields=['id','member', 'date', 'status']    
        read_only_fields = ['id'] 


class Membership_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Membership
        fields=['id','member', 'plan_type', 'start_date', 'end_date']
        read_only_fields = ['id', 'member']


class Progress_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Progress
        fields=['id','member', 'date', 'weight']
        read_only_fields = ['id', 'member']


