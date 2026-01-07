from django.db import models
from django.contrib.auth.models import AbstractUser
from app import choices

# Create your models here.

class CustomUser(AbstractUser):
    role=models.CharField(max_length=10,choices=choices.CustomUser_Role.choices,default='Member')
    address=models.CharField(max_length=50,blank=True,null=True)
    phone_number=models.CharField(max_length=50,blank=True,null=True)

    def __str__(self):
        return self.username

class Workout_Plan(models.Model):
    trainer=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    title=models.CharField(max_length=50) 
    goal=models.CharField(max_length=100)

    def __str__(self):
        return self.title

class Exercise(models.Model):
    workout_plan=models.ForeignKey(Workout_Plan,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    sets=models.IntegerField()
    reps=models.IntegerField()
    rest_time=models.DurationField()

    def __str__(self):
        return self.name

class Diet_Plan(models.Model):
    trainer=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name='dietplan_as_trainer')
    member=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name='dietplan_as_member')
    meal_time=models.DateTimeField()
    items=models.CharField(max_length=100)
    calories=models.IntegerField() 

    def __str__(self):
        return f"{self.trainer.username} → {self.member.username} ({self.meal_time.strftime('%Y-%m-%d %H:%M')})"



class Attendance(models.Model):
    member=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    date=models.DateField()
    status=models.CharField(max_length=50,choices=choices.Status_Choices.choices)

    class Meta:
        unique_together = ('member', 'date')

    def __str__(self):
        return str(self.date)  


class Membership(models.Model):
    member=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    plan_type=models.CharField(max_length=100,choices=choices.PlanType_Choices.choices,default='Basic')
    start_date=models.DateField()
    end_date=models.DateField()

    class Meta:
        unique_together = ('member', 'plan_type')

    def __str__(self):
        return f'{self.member.username}-{self.plan_type}'   


class Progress(models.Model):
    member=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    date=models.DateField()
    weight=models.IntegerField()  

    def __str__(self):
        return f"{self.member.username} - {self.date}"

