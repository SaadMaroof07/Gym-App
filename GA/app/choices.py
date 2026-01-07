from django.db import models

class CustomUser_Role(models.TextChoices):
    ADMIN='Admin'
    TRAINER='Trainer'
    MEMBER='Member'

class Status_Choices(models.TextChoices):
    PRESENT='Present'
    ABSENT='Absent'

class PlanType_Choices(models.TextChoices):
    BASIC='Basic'
    PLATINIUM='Platinium'
    GOLD='Gold'    

