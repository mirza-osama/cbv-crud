from django.db import models

class Student(models.Model):
    
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    phone = models.CharField(max_length=15)
    student_class = models.CharField(max_length=50)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:

        ordering = ['-id']

        verbose_name = "Student"

        verbose_name_plural = "Students"
    
    def __str__(self):
        return self.name
    
# Create your models here.
