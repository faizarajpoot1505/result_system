from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    roll_number = models.CharField(max_length=20)
    class_name = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username
    

class Subject(models.Model):
    name = models.CharField(max_length=100)
    total_marks = models.IntegerField()

    def __str__(self):
        return self.name
    

class Result(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    obtained_marks = models.IntegerField()

    def calculate_grade(self):
        percantage = (self.obtained_marks / self.subject.total_marks) * 100

        if percantage >= 80:
            return "A"
        elif percantage >= 70:
            return "B"
        elif percantage >= 60:
            return "C"
        elif percantage >= 50:
            return "D"
        else:
            return "F"
        
    def __str__(self):
        return f"{self.student.user.username} - {self.subject.name}"
     
