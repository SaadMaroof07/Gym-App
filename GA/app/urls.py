from django.urls import path,include
from rest_framework.routers import DefaultRouter
from app import views

router=DefaultRouter()
router.register('signup',views.SignUpView)
router.register('workoutplan',views.Workoutplan_ViewSet)
router.register('exercise',views.Exercise_ViewSet)
router.register('dietplan',views.Dietplan_ViewSet)
router.register('attendance',views.Attendance_ViewSet)
router.register('membership',views.Membership_ViewSet)
router.register('progress',views.Progress_ViewSet)

urlpatterns = [
    path('',include(router.urls)),
]
