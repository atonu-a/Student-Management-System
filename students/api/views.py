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


@api_view(['GET', 'PUT','PATCH', 'DELETE'])
def student_details(request, pk):
    student = get_object_or_404(Student, id = pk)
    if request.method == "GET":
        serializer = StudentSeralizer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    
    elif request.method == "PUT":
        serializer = StudentSeralizer(student, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        # PUT --> Total data tai deya lage
        # PATCH --> Shudhu je data edit korte chai, seta deya lage
    elif request.method == "PATCH":
        serializer = StudentSeralizer(student, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == "DELETE":
        student.delete()
        return Response({'message' : 'Student has been deleted successfully'})


@api_view(['POST'])
def create_student(request):
    if request.method == 'POST':
        serializer = StudentSeralizer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)