from django.urls import path,include
from . import views

from rest_framework.routers import DefaultRouter
 

router = DefaultRouter()
router.register('students',views.StudentViewSet)
urlpatterns =[
    # path('students/',views.students_list),
    # path('students/<int:id>/',views.student_detail)

    # path('students/',StudentAPIView.as_view()),
    # path('students/<int:pk>/',StudentAPIView.as_view()),

    # path('students/',views.StudentListCreateView.as_view()),
    # path('students/',student_api),
    # path('students/<int:pk>/',views.StudentDetailview.as_view()),
    # path('students/<int:pk>/',student_api),
    # path('login/',views.login_view),
    # path('profile/',views.profile),
    path('',include(router.urls))


]