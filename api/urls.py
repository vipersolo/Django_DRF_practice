from django.urls import path,include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register(r'employee',views.EmployeeViewSet,basename='employee')
router.register(r'blogs',views.BlogsViewSet,basename="blogs")
router.register(r'comments',views.CommentsViewSet,basename="comments")

urlpatterns =[
    path('students/',views.students_view),
    path('students/<int:pk>/',views.student_detail_view),

    # path('employees/',views.Employees.as_view()),
    # path('employees/<int:pk>/',views.EmployeeDetail.as_view()),

    path('',include(router.urls)),
]