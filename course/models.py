from django.db import models

# Create your models here.
class Courses(models.Model):
    course_icon=models.CharField(max_length=50)
    course_title=models.CharField(max_length=50)
    course_desc=models.TextField()
    course_price=models.CharField(max_length=10)
    course_duration=models.CharField(max_length=10)
     
