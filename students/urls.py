from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.StudentsList.as_view(), name="home"),
    # path('', views.home, name="home"),
    path('create-student/', views.create_student, name="create"),
    path('delete-student/<int:id>', views.delete_student, name="delete"),
    path('update-student/<int:id>', views.UpdateStudent.as_view(), name="update"),
    # path('update-student/<int:id>', views.update_student, name="update"),
    
]

