from .serializers import StudentSeralizer
from rest_framework.response import Response
from rest_framework import status
from students.models import Student
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404

@api_view()
def students_list(request):
    
    students = Student.objects.all()
    serializer = StudentSeralizer(students, many = True)
    
    return Response(serializer.data)


@api_view()
def student_details(request, pk):
    
    student = get_object_or_404(Student, id = pk)
    serializer = StudentSeralizer(student)
    
    return Response(serializer.data)


@api_view(['POST'])
def create_student(request):
    if request.method == 'POST':
        serializer = StudentSeralizer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)