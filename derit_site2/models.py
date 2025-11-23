from django.db import models
from django.contrib.auth.models import User,AbstractUser


class Degree(models.Model):# model for table in sql with name Degree
    degree=models.CharField(max_length=200)#create field called title that is varchar(200)
    degree_description=models.TextField()

class Course(models.Model):# model for table in sql with name Course
    course_id=models.CharField(max_length=20)#create field called title that is varchar(20)
    course_name=models.CharField(max_length=50)#create field called title that is varchar(50)
    course_description=models.TextField()
    degree=models.CharField(max_length=200)#create field called title that is varchar(200)
    course_credits=models.IntegerField()
    course_level=models.CharField(max_length=20)
    course_path=models.CharField(max_length=20)#create field called title that is varchar(20)
    choose_or_not=models.CharField(max_length=20)#create field called title that is varchar(20)
    #this is a field when you have to choose a course or it is fixed
    fall_semester=models.CharField(max_length=5)#create field called title that is varchar(5)
    spring_semester=models.CharField(max_length=5)#create field called title that is varchar(5)
    summer_term=models.CharField(max_length=5)#create field called title that is varchar(5)
    summer_1=models.CharField(max_length=5)#create field called title that is varchar(5)
    summer_2=models.CharField(max_length=5)#create field called title that is varchar(5)

class Prerequisites(models.Model):# model for table in sql with name Prerequisites  
    #i made a new class (table in sql) because one course can have many prerequisites
    #course id is needed and the course id of the course i want to take
    #first the course i want to take
    wanted_course_id=models.CharField(max_length=20)#create field called twanted_course_iditle that is varchar(20)
    #the prerequisite course
    prerequisite_course_id=models.CharField(max_length=20)#create field called title that is varchar(20)

class Grades(models.Model):# model for table in sql with name Grades
    course_id=models.CharField(max_length=20)#create field called course_id that is varchar(20)
    student_id=models.IntegerField()
    grade=models.CharField(max_length=5, blank=True, null=True)#create field called title that is varchar(5)


class Emphasis(models.Model):# model for table in sql with name Emphasis
    degree=models.IntegerField()
    emphasis_name=models.CharField(max_length=255)#create field called emphasis that is varchar(255)

class CourseEmphasis(models.Model):# model for table in sql with name CourseEmphasis
    wanted_course_id=models.CharField(max_length=20)#create field called twanted_course_iditle that is varchar(20)
    emphasis_id=models.IntegerField()

class CustomUser(AbstractUser): #model to create a new custom table for users adding degree_id column.
    degree_id = models.IntegerField(default=0)