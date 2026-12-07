from django.urls import path, include
from . import views
urlpatterns = [
    path("", views.students_list),
    path("create/", views.create_student),
    path("<int:pk>/", views.student_details),
]