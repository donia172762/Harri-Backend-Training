from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_students, name='student-list'),
    path('<int:id>/', views.delete_student, name='delete-student'),
    path('update/<int:id>/', views.update_student, name='update-student'),
]
