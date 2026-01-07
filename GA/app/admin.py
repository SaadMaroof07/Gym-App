from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from app.models import CustomUser
from app import models


# Register your models here.


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('id','username','email', 'role', 'address','phone_number', 'is_staff', 'is_active')
    list_filter = ('role', 'is_active', 'is_staff')
    search_fields = ('username', 'email', 'Phone_number')

    fieldsets = (
        ('Account Info', {
            'fields': ('username', 'password')
        }),
        ('Personal Info', {
            'fields': ('first_name', 'last_name', 'email', 'role', 'address', 'phone_number')
        }),
        ('Permissions', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username', 'email', 'role', 'address', 'phone_number',
                'password1', 'password2', 'is_active', 'is_staff'
            ),
        }),
    )

    ordering = ('username',)


@admin.register(models.Workout_Plan)
class WorkoutPlanAdmin(admin.ModelAdmin):
    list_display = ('trainer','id', 'title', 'goal' )  
    search_fields = ('title', 'goal', 'trainer__username')  
    list_filter = ('trainer',)  


@admin.register(models.Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ('id','workout_plan','name', 'sets', 'reps', 'rest_time')
    list_filter = ('workout_plan',)
    search_fields = ('name',)

@admin.register(models.Diet_Plan)
class DietPlanAdmin(admin.ModelAdmin):
    list_display = ('id','trainer', 'member', 'meal_time', 'items', 'calories')
    list_filter = ('trainer', 'member')
    search_fields = ('items',)    

@admin.register(models.Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('id','member', 'date', 'status')
    list_filter = ('status',)
    search_fields = ('member__username',)    

@admin.register(models.Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ('id','member', 'plan_type', 'start_date', 'end_date')
    list_filter = ('plan_type',)
    search_fields = ('member__username',)    

@admin.register(models.Progress)
class ProgressAdmin(admin.ModelAdmin):
    list_display = ('id','member', 'date', 'weight')
    list_filter = ('member',)
    search_fields = ('member__username',)    