from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from django.contrib import messages
from .models import Student

#=====================================
#   Home Page with students list
#=====================================

def home(request):
    students = Student.objects.all()
    total_students = students.count()
    context = {
        "students": students,
        'total_students':total_students,
    }
    
    return render(request, "base.html", context)



#======================
#   Creating Student
#======================
def create_student(request):
    form = StudentForm()
    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Student created successfully!")
            return redirect("home")
    return render(request, "create-student.html", {"form": form})


#===============================
#   Deleting a Student
#===============================
def delete_student(request, id):
    student = get_object_or_404(Student,id = id )
    student.delete()
    messages.success(request, "Student deleted successfully")
    return redirect("home")
    
    
# ============================
#   Updating a Student
# ============================
def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(instance=student)
    if request.method == "POST":
        form = StudentForm(data=request.POST, instance=student)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully")
            return redirect("home")
    return render(request, "update-student.html", {"form":form})
