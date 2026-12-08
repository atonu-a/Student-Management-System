from typing import Any

from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from django.contrib import messages
from .models import Student
from django.urls import reverse_lazy
from django.views.generic import ListView, UpdateView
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

#   For class based views
class StudentsList(ListView):
    model = Student
    template_name = 'base.html'
    context_object_name = 'students'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data( **kwargs)
        context["total_students"] = context["students"].count()
            
        return context
        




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

# ============================
#   For class based views
# ============================
class UpdateStudent(UpdateView):
    model = Student
    template_name = "update-student.html"
    form_class = StudentForm
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'id'
    def form_valid(self, form):
        """If the form is valid, save the associated model."""
        messages.success(self.request, "Student updated successfully")
        return super().form_valid(form)  
    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['edit'] = True
    
