from django.urls import path, include
from . import views
urlpatterns = [
    path("", views.StudentListCreateView.as_view()),
    path("<int:pk>/", views.StudentDetailsView.as_view()),
]