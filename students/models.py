from django.db import models
from shared.models import TimeStampMixin
from django.core.validators import MinValueValidator, MaxValueValidator



class Student(TimeStampMixin):
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=100)
    age = models.IntegerField(
        validators=[MinValueValidator(3), MaxValueValidator(30)]
    )
    
    department = models.CharField(max_length=100)
    
    
    def __str__(self) -> str:
        return f"{self.name}"
    

class ExamResult(TimeStampMixin):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="results")
    semester = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(8)]
    )
    gpa = models.FloatField(
        validators=[MinValueValidator(1.00), MaxValueValidator(4.00)]
    )
    def __str__(self) -> str:
            return f"{self.student.name} --> {self.gpa}"