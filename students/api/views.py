from .serializers import StudentSerializer, ResultSerializer
from rest_framework.response import Response
from rest_framework import status
from students.models import Student, ExamResult
from rest_framework.decorators import api_view
from rest_framework import generics
from django.shortcuts import get_object_or_404


# =====================================
#           class based views
# =====================================

# For Student List Showing and Creating..........
class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
# For a Single Student Data Showing, Updating, and Removing..........
class StudentDetailsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    
class ResultListCreateView(generics.ListCreateAPIView):
    queryset = ExamResult.objects.all()
    serializer_class = ResultSerializer
    
class ResultDetailsView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ResultSerializer
    queryset = ExamResult.objects.all()