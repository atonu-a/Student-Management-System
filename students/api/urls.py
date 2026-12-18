from django.urls import path, include
from . import views
urlpatterns = [
    path("", views.StudentListCreateView.as_view()),
    path("<int:pk>/", views.StudentDetailsView.as_view()),
    path("<int:pk>/results/", views.ResultListCreateView.as_view(), name="result_list"),
    path("results/<pk>/", views.ResultDetailsView.as_view(), name="results"),
]