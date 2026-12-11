from .serializers import StudentSeralizer
from rest_framework.response import Response
from rest_framework import status
from students.models import Student
from rest_framework.decorators import api_view
from rest_framework import generics
from django.shortcuts import get_object_or_404


# =====================================
#           class based views
# =====================================

# For Student List Showing and Creating..........
class StudentListCreateView(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSeralizer
    
# For a Single Student Data Showing, Updating, and Removing..........
class StudentDetailsView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSeralizer