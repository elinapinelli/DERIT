from email.message import EmailMessage
from io import BytesIO
from django.shortcuts import render, redirect
from django.http import HttpResponse,JsonResponse #HttpResponse-> metatrepei ta keimena se html
from .models import Degree,Course,Prerequisites,Emphasis,CourseEmphasis,Grades,CustomUser as User
from django.db.models import Q,Avg,Sum
from django.contrib.auth.decorators import login_required
#from .forms import ProfileUpdateForm
import json
from django.conf import settings
import os
from django.contrib import messages
from datetime import date
from django.http import JsonResponse
from django.core.mail import EmailMessage
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from io import BytesIO
import json
from difflib import get_close_matches
from datetime import datetime
import copy
import random


def about(request):#function that serves the about page of the site
    return render(request,"about.html")

def home(request):#function that serves the central page of the site
    # group by producy id and i find the average rating. Then i sort them desceding and then i keep the first 3 
    # best_average_ratings=Rating.objects.values("product_id").annotate(avg_rating=Avg("rating")).order_by("-avg_rating")[:3]
    # # i take the first 3 product id in a list
    # top_product_ids=[]
    # for rating in best_average_ratings:
    #     top_product_ids.append(rating["product_id"])
    # print(top_product_ids)
    # # i take from product array the products with their id
    # top_products=Product.objects.filter(id__in=top_product_ids)
    return render(request,"home.html")

def adddegree(request):
    if request.method == 'POST':
        degree=request.POST["degree"]
        degree_description=request.POST["degree_description"]
        
        
        Degree.objects.create(degree=degree,degree_description=degree_description)
        messages.success(request,f"You add a degree ({degree}) successfully")
        return  render(request,"add_degree.html")

    elif request.method == 'GET':        
        return render(request,"add_degree.html")

def updatedegree(request,degree_id):
    degree_by_id=Degree.objects.get(id=degree_id)#get degree by id
    if request.method == 'POST':
        degree=request.POST["degree"]
        degree_description=request.POST["degree_description"]
        degree_by_id.degree=degree
        degree_by_id.degree_description=degree_description
        degree_by_id.save()    
        messages.success(request, f'Degree ({degree}) update successfully !!')
        return redirect("degrees")
    elif request.method == 'GET':
        return  render(request,"add_degree.html",{"degree":degree_by_id})
    
def deletedegree(request,id):#function that serves the degree page of the site
    if request.method == 'GET':
        degree_by_id=Degree.objects.get(id=id)#get degree by id
        degree_by_id.delete()
        messages.success(request,f"Degree ({degree_by_id.degree}) deleted successfully")
        return redirect("degrees")
    
def degrees(request):#function that serves the degrees page of the site
    degrees_list=Degree.objects.all()#i take the degrees from the database
    
    # I convert the data of the degrees from django to the list in order to pass to javascript
    degrees_json=[{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list]
 
   
    return render(request,"degrees.html",{"degrees_json":degrees_json})

def courses(request):#function that serves the courses page of the site
    
    courses_list=Course.objects.all()#i take the courses from the database
    
    
    # I convert the data of the courses from django to the list in order to pass to javascript
    courses_json=[{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,
                              "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                              "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                              "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2} for course in courses_list]
 
    degrees_list=Degree.objects.all()#i take the degrees from the database
    
    # I convert the data of the degrees from django to the list in order to pass to javascript
    degrees_json=[{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list]
    for course in courses_json: #to keep only for specific courses the prerequisites
        course["degree_id"] = next((d["id"] for d in degrees_json if d["degree"] == course["degree"]),None)
        #i take the prerequisite
        pre_list=Prerequisites.objects.filter(wanted_course_id=course["course_id"])
        pre_json=[{"wanted_course_id":pre.wanted_course_id,"prerequisite_course_id":pre.prerequisite_course_id} for pre in pre_list]
        # i created an empty list in order to put inside every pre of the course, if there is any 
        pre_course_json=[]
        for pre in pre_json:    
            pre_course_list=Course.objects.filter(course_id=pre["prerequisite_course_id"])
            # with filter i take only 1 in the list, so i take 0 so i can take the first 
            pre_course_json.append([{"course_id":pre_course.course_id,"course_name":pre_course.course_name,"course_level":pre_course.course_level} for pre_course in pre_course_list][0])
        course["prerequisites"]=pre_course_json
        if "prerequisites" not in course:
            course["prerequisites"]=[]

    for course in courses_json: #to keep only for specific courses the emphasis
        #i take the emphasis
        emp_list=CourseEmphasis.objects.filter(wanted_course_id=course["course_id"])
        emp_json=[{"wanted_course_id":emp.wanted_course_id,"emphasis_id":emp.emphasis_id} for emp in emp_list]
        # i created an empty list in order to put inside every emp of the course, if there is any 
        emp_course_json=[]
        for emp in emp_json:    
            emp_course_list=Emphasis.objects.filter(id=emp["emphasis_id"])
            # with filter i take only 1 in the list, so i take 0 so i can take the first 
            emp_course_json.append([{"id":emp_course.id,"emphasis_name":emp_course.emphasis_name} for emp_course in emp_course_list][0])
        course["emphasis"]=emp_course_json
        if "emphasis" not in course:
            course["emphasis"]=[]
    return render(request,"courses.html",{"courses_json":courses_json})

def addcourse(request):
    if request.method == 'POST':
        course_id=request.POST["course_id"]
        course_name=request.POST["course_name"]
        course_description=request.POST["course_description"]
        degree=request.POST["degree"]
        course_credits=request.POST["course_credits"]
        course_level=request.POST["course_level"]
        course_path=request.POST["course_path"]
        # path_category=request.POST["path_category"]
        choose_or_not=request.POST["choose_or_not"]
        fall_semester=request.POST["fall_semester"]
        spring_semester=request.POST["spring_semester"]
        summer_term=request.POST["summer_term"]
        summer_1=request.POST["summer_1"]
        summer_2=request.POST["summer_2"]

        try:
            degree=int(degree)
            degree_obj = Degree.objects.get(id=degree)
            degree=degree_obj.degree
        except:
            pass
        
        Course.objects.create(course_id=course_id,course_name=course_name,course_description=course_description,
                              degree=degree,course_credits=course_credits,course_level=course_level,course_path=course_path,
                              choose_or_not=choose_or_not,fall_semester=fall_semester,
                              spring_semester=spring_semester,summer_term=summer_term,summer_1=summer_1,summer_2=summer_2)
        prerequisites=request.POST.getlist("prerequisites")
       
        #I split with comma to take the id
        for pre_str in prerequisites:
            if pre_str!="None" and pre_str!="":#if it has prerequisites put it in the database
                pre_id=pre_str.split(",")[0]
                Prerequisites.objects.create(wanted_course_id=course_id,prerequisite_course_id=pre_id)
        # name="courseemphasis" from html 
        emphasis=request.POST.getlist("courseemphasis")
        for emp in emphasis:
            CourseEmphasis.objects.create(wanted_course_id=course_id,emphasis_id=emp)

        # print("prerequisites",prerequisites)
        messages.success(request,f"You add a course ({course_id}, {course_name}) successfully")
        # return  render(request,"add_course.html")
        return redirect("/addcourse")

    elif request.method == 'GET':      
        unique_degrees=list(Degree.objects.values())
        emphasis=list(Emphasis.objects.values())
        unique_courses_list=list(Course.objects.values('course_id', 'course_level', 'course_name').order_by('course_level', 'course_id'))
        unique_courses=[]
        for un in unique_courses_list:
            un_str=f'{un["course_id"]}, {un["course_name"]}, {un["course_level"]}'
            unique_courses.append(un_str)
        # print("unique_courses",unique_courses)
        return render(request,"add_course.html",{"yes_no_list":["yes","no"],"course_path_list":["Liberal Education Required","Concentration","Emphasis"],
                                                 "unique_degrees":unique_degrees,"unique_courses":unique_courses,"emphasis":emphasis})



def updatecourse(request,id):
    course_by_id=Course.objects.get(id=id)#get course by id
    if request.method == 'POST':
        course_id=request.POST["course_id"]
        course_name=request.POST["course_name"]
        course_description=request.POST["course_description"]
        degree=request.POST["degree"]
        course_credits=request.POST["course_credits"]
        course_level=request.POST["course_level"]
        course_path=request.POST["course_path"]
        # path_category=request.POST["path_category"]
        choose_or_not=request.POST["choose_or_not"]
        fall_semester=request.POST["fall_semester"]
        spring_semester=request.POST["spring_semester"]
        summer_term=request.POST["summer_term"]
        summer_1=request.POST["summer_1"]
        summer_2=request.POST["summer_2"]
        try:
            degree=int(degree)
            degree_obj = Degree.objects.get(id=degree)
            degree=degree_obj.degree
        except:
            pass
        
        
        course_by_id.course_id=course_id
        course_by_id.course_name=course_name
        course_by_id.course_description=course_description
        course_by_id.degree=degree
        course_by_id.course_credits=course_credits
        course_by_id.course_level=course_level
        course_by_id.course_path=course_path
        # course_by_id.path_category=path_category
        course_by_id.choose_or_not=choose_or_not
        course_by_id.fall_semester=fall_semester
        course_by_id.spring_semester=spring_semester
        course_by_id.summer_term=summer_term
        course_by_id.summer_1=summer_1
        course_by_id.summer_2=summer_2

       
        course_by_id.save()    

        Prerequisites.objects.filter(wanted_course_id=course_id).delete()
        prerequisites=request.POST.getlist("prerequisites")       
        #I split with comma to take the id
        for pre_str in prerequisites:
            if pre_str!="None" and pre_str!="":#if it has prerequisites put it in the database
                pre_id=pre_str.split(",")[0]
                Prerequisites.objects.create(wanted_course_id=course_id,prerequisite_course_id=pre_id)
        
        CourseEmphasis.objects.filter(wanted_course_id=course_id).delete()
        emphasis=request.POST.getlist("courseemphasis")
        for emp in emphasis:
            if emp!="":
                CourseEmphasis.objects.create(wanted_course_id=course_id,emphasis_id=emp)
        messages.success(request, f'Course ({course_name}) update successfully !!')
        return redirect("courses")
    elif request.method == 'GET':
        unique_degrees=list(Degree.objects.values())
        emphasis=list(Emphasis.objects.values())
        unique_courses_list=list(Course.objects.values('course_id', 'course_level', 'course_name').order_by('course_level', 'course_id'))
        unique_courses=[]
        for un in unique_courses_list:
            un_str=f'{un["course_id"]}, {un["course_name"]}, {un["course_level"]}'
            unique_courses.append(un_str)
        prerequisites=list(Prerequisites.objects.filter(wanted_course_id=course_by_id.course_id).values())
        prerequisites_str=[]
        for pre in prerequisites:
            #for every prereq i take the name and level of the course
            pre_course=Course.objects.values().get(course_id=pre["prerequisite_course_id"])
            pre_str=f'{pre_course["course_id"]}, {pre_course["course_name"]}, {pre_course["course_level"]}'
            prerequisites_str.append(pre_str) 
        # from course epmhasis i took only the specific course that i want to update 
        course_emphasis=list(CourseEmphasis.objects.filter(wanted_course_id=course_by_id.course_id))
        course_emphasis_json=[{"id":cou_emp.id,"wanted_course_id":cou_emp.wanted_course_id,"emphasis_id":cou_emp.emphasis_id} for cou_emp in course_emphasis]
        print(course_by_id.course_path)
        print(course_emphasis_json)
        return  render(request,"add_course.html",{"course":course_by_id,"yes_no_list":["yes","no"],
                                                  "course_path_list":["Liberal Education Required","Concentration","Emphasis"],
                                                  "unique_degrees":unique_degrees,"unique_courses":unique_courses,
                                                  "prerequisites":prerequisites_str,"emphasis":emphasis,"course_emphasis_list":course_emphasis_json})
    
def deletecourse(request,id):#function that serves the course page of the site
    if request.method == 'GET':
        course_by_id=Course.objects.get(id=id)#get course by id
        Prerequisites.objects.filter(wanted_course_id=course_by_id.course_id).delete()
        CourseEmphasis.objects.filter(wanted_course_id=course_by_id.course_id).delete()
        course_by_id.delete()
        messages.success(request,f"Course ({course_by_id.course_name}) deleted successfully")
        return redirect("courses")    
    
def addemphasis(request):
    if request.method == 'POST':
        degree=request.POST["degree"]
        emphasis_name=request.POST["emphasis_name"]
    
        Emphasis.objects.create(degree=degree,emphasis_name=emphasis_name)
        
     
        messages.success(request,f"You added an emphasis ({degree}, {emphasis_name}) successfully")
        # return  render(request,"add_course.html")
        return redirect("/addemphasis")

    elif request.method == 'GET':      
        unique_degrees=list(Degree.objects.values())
        # print(unique_degrees)
        # print("unique_courses",unique_courses)
        return render(request,"add_emphasis.html",{"unique_degrees":unique_degrees})

def emphasis(request):#function that serves the emphasis page of the site
    emphasis_list=Emphasis.objects.all()#i take the emphasis from the database
    
    # I convert the data of the emphasis from django to the list in order to pass to javascript
    emphasis_json=[{"id":emp.id,"degree":emp.degree,"degree_id":emp.degree,"emphasis_name":emp.emphasis_name} for emp in emphasis_list]
    degrees_list=Degree.objects.all()#i take the degrees from the database
    
    # I convert the data of the degrees from django to the list in order to pass to javascript
    degrees_json=[{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list]

    # i go inside the emphasis and then inside all the degrees and replace in emphasis the degree id with the degree name 
    for emp in emphasis_json:
        for deg in degrees_json:
            if  emp["degree"]==deg["id"]:
                emp["degree"]=deg["degree"]
                break
   
    return render(request,"emphasis.html",{"emphasis_json":emphasis_json})

def deleteemphasis(request,id):#function that serves the emphasis page of the site
    if request.method == 'GET':
        emphasis_by_id=Emphasis.objects.get(id=id)#get emphasis by id
        emphasis_by_id.delete()
        messages.success(request,f"Emphasis ({emphasis_by_id.emphasis_name}) deleted successfully")
        return redirect("emphasis")

def updateemphasis(request,id):
    emphasis_by_id=Emphasis.objects.get(id=id)#get emphasis by id
    if request.method == 'POST':
        emphasis_name=request.POST["emphasis_name"]
        degree=request.POST["degree"]
        emphasis_by_id.degree=degree
        emphasis_by_id.emphasis_name=emphasis_name
        emphasis_by_id.save()    
        messages.success(request, f'Emphasis ({emphasis_name}) update successfully !!')
        return redirect("emphasis")
    elif request.method == 'GET':
        unique_degrees=list(Degree.objects.values())
        # print(unique_degrees)
        # print("unique_courses",unique_courses)
        return render(request,"add_emphasis.html",{"unique_degrees":unique_degrees,"emphasis":emphasis_by_id})  

def courseenrollment(request):
    if request.method == 'POST':
        student_id=request.POST["student_id"]
        selected_courses=request.POST.getlist("selected_courses")
        print("student_id",student_id)
        print("selected_courses",selected_courses)
        grades = Grades.objects.filter(Q(grade='F') | Q(grade__isnull=True),student_id=student_id)
        grades_json={grade.course_id:{"id":grade.id,"student_id":grade.student_id,"course_id":grade.course_id,"grade":grade.grade} for grade in grades}
        print(grades_json)
        for grade_json in grades_json.values():
            if grade_json["grade"] is None and grade_json["course_id"] not in selected_courses:
                Grades.objects.filter(course_id=grade_json["course_id"], student_id=student_id).delete()
            elif grade_json["course_id"] in selected_courses:
                selected_courses.remove(grade_json["course_id"])
        for sel_course in selected_courses:
            Grades.objects.create(student_id=student_id,course_id=sel_course)
        messages.success(request, f'Courses Enrollment (student_id:{student_id}) created successfully !!')
        return redirect("home")
    elif request.method == 'GET':
        if request.user.is_authenticated:   
            if not request.user.is_staff:   # check if user is student
                degrees_list=Degree.objects.all()#i take the degrees from the database
    
                # I convert the data of the degrees from django to the list in order to pass to javascript
                degrees_json={degree.id:{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list}
                degree=degrees_json[request.user.degree_id]["degree"]
                courses_for_degree=Course.objects.filter(degree=degree)
                
                courses_for_degree_json={str(request.user.degree_id):{course.course_id:{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,"degree_id":request.user.degree_id,
                              "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                              "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                              "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2,"prerequisites":{}} for course in courses_for_degree}}
                # print("courses_for_degree_json",courses_for_degree_json)
                prereq_list=Prerequisites.objects.all()
                for pre in prereq_list:
                    if pre.wanted_course_id in courses_for_degree_json[str(request.user.degree_id)]:
                        courses_for_degree_json[str(request.user.degree_id)][pre.wanted_course_id]["prerequisites"][pre.prerequisite_course_id]={"id":pre.id,"wanted_course_id":pre.wanted_course_id,"prerequisite_course_id":pre.prerequisite_course_id}
                # print("courses_for_degree_json",courses_for_degree_json)
                student_courses=Grades.objects.filter(student_id=request.user.id)
                if not student_courses.exists():   # preferred check
                    student_courses_json={str(request.user.id):{}}
                else:
                    student_courses_json={str(request.user.id):{st_course.course_id:{"id":st_course.id,"course_id":st_course.course_id,"student_id":st_course.student_id,"grade":st_course.grade}for st_course in student_courses}}
                # print("student_courses_json",student_courses_json)
                return render(request,"course_enrollment.html",{"courses_for_degree_json":json.dumps(courses_for_degree_json),"student_courses_json":json.dumps(student_courses_json),"student_id":request.user.id,"student_degree":request.user.degree_id})  
            else:#if student is admin
                degrees_list=Degree.objects.all()#i take the degrees from the database
                # I convert the data of the degrees from django to the list in order to pass to javascript
                degrees_json={degree.id:{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description,"students":{}} for degree in degrees_list}
                prereq_list=Prerequisites.objects.all()
                courses_for_degree_json={}
                for degree_json in degrees_json.values():
                    courses_for_degree=Course.objects.filter(degree=degree_json["degree"])

                    courses_for_degree_json[str(degree_json["id"])]={course.course_id:{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,"degree_id":request.user.degree_id,
                              "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                              "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                              "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2,"prerequisites":{}} for course in courses_for_degree}
                    for pre in prereq_list:
                        if pre.wanted_course_id in courses_for_degree_json[str(degree_json["id"])]:
                            courses_for_degree_json[str(degree_json["id"])][pre.wanted_course_id]["prerequisites"][pre.prerequisite_course_id]={"id":pre.id,"wanted_course_id":pre.wanted_course_id,"prerequisite_course_id":pre.prerequisite_course_id}
                students=User.objects.filter(is_superuser=0,is_staff=0)
                student_courses_json={}
          
                for student in students:
                    degrees_json[student.degree_id]["students"][student.id]={"id":student.id,"username":student.username,"first_name":student.first_name,"last_name":student.last_name,"email":student.email}
                    student_courses=Grades.objects.filter(student_id=student.id)
                    if not student_courses.exists():   # preferred check
                        student_courses_json[str(student.id)]={}
                    else:
                        student_courses_json[str(student.id)]={st_course.course_id:{"id":st_course.id,"course_id":st_course.course_id,"student_id":st_course.student_id,"grade":st_course.grade}for st_course in student_courses}
                return render(request,"course_enrollment.html",{"courses_for_degree_json":json.dumps(courses_for_degree_json),"student_courses_json":json.dumps(student_courses_json),"degrees_json":json.dumps(degrees_json)})  


def addgrade(request):
    if request.method == 'POST':
        grade_id=request.POST["id"]
        grade=request.POST["grade"]
        Grades.objects.filter(id=grade_id).update(grade=grade)
        messages.success(request, f'Grade added successfully !!')
        return redirect("addgrade")

    elif request.method == 'GET':      
        degrees_list=Degree.objects.all()
        degrees_json={degree.id:{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description,"students":{}} for degree in degrees_list}
        courses_for_degree_json={}
        for degree_json in degrees_json.values():
                courses_for_degree=Course.objects.filter(degree=degree_json["degree"])

                courses_for_degree_json[str(degree_json["id"])]={course.course_id:{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,"degree_id":request.user.degree_id,
                            "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                            "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                            "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2,"prerequisites":{}} for course in courses_for_degree}
        students=User.objects.filter(is_superuser=0,is_staff=0)
        student_courses_json={}
        for student in students:
            degrees_json[student.degree_id]["students"][student.id]={"id":student.id,"username":student.username,"first_name":student.first_name,"last_name":student.last_name,"email":student.email}
            student_courses = Grades.objects.filter(Q(grade='F') | Q(grade__isnull=True),student_id=student.id)
            if not student_courses.exists():   # preferred check
                student_courses_json[str(student.id)]={}
            else:
                student_courses_json[str(student.id)]={st_course.course_id:{"id":st_course.id,"course_id":st_course.course_id,"student_id":st_course.student_id,"grade":st_course.grade,"course_name":courses_for_degree_json[str(student.degree_id)][st_course.course_id]["course_name"]}for st_course in student_courses}
        return render(request,"add_grade.html",{"student_courses_json":json.dumps(student_courses_json),"degrees_json":json.dumps(degrees_json)})

def updategrade(request):
    if request.method == 'POST':
        grade_id=request.POST["id"]
        grade=request.POST["grade"]
        if grade=="null":
            print("mp")
            grade_obj = Grades.objects.filter(id=grade_id).first()
            course_id = grade_obj.course_id
            student_id = grade_obj.student_id
            
            Grades.objects.create(course_id=course_id,student_id=student_id)
            grade_obj.delete()
        else:
            Grades.objects.filter(id=grade_id).update(grade=grade)
        messages.success(request, f'Grade updated successfully !!')
        return redirect("updategrade")

    elif request.method == 'GET':      
        degrees_list=Degree.objects.all()
        degrees_json={degree.id:{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description,"students":{}} for degree in degrees_list}
        courses_for_degree_json={}
        for degree_json in degrees_json.values():
                courses_for_degree=Course.objects.filter(degree=degree_json["degree"])

                courses_for_degree_json[str(degree_json["id"])]={course.course_id:{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,"degree_id":request.user.degree_id,
                            "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                            "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                            "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2,"prerequisites":{}} for course in courses_for_degree}
        students=User.objects.filter(is_superuser=0,is_staff=0)
        student_courses_json={}
        for student in students:
            degrees_json[student.degree_id]["students"][student.id]={"id":student.id,"username":student.username,"first_name":student.first_name,"last_name":student.last_name,"email":student.email}
            student_courses = Grades.objects.exclude( Q(grade__isnull=True)).filter(student_id=student.id)
            if not student_courses.exists():   # preferred check
                student_courses_json[str(student.id)]={}
            else:
                student_courses_json[str(student.id)]={st_course.course_id:{"id":st_course.id,"course_id":st_course.course_id,"student_id":st_course.student_id,"grade":st_course.grade,"course_name":courses_for_degree_json[str(student.degree_id)][st_course.course_id]["course_name"]}for st_course in student_courses}
        return render(request,"update_grade.html",{"student_courses_json":json.dumps(student_courses_json),"degrees_json":json.dumps(degrees_json)})

def chatbot(request):
    def get_courses_that_contains_something(question:str):
        degrees_list=Degree.objects.all()#i take the degrees from the database
        
        # I convert the data of the degrees from django to the list in order to pass to javascript
        degrees_json={degree.id:{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list}
        degree=degrees_json[request.user.degree_id]["degree"]
        courses_for_degree=Course.objects.filter(degree=degree)
        
        courses_for_degree_json={course.course_id:{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,"degree_id":request.user.degree_id,
                        "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                        "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                        "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2,"prerequisites":{}} for course in courses_for_degree}
        to_search=question.split("related to")[1].replace("and","")
        found_json={}
        # from pprint import pprint
        for key,course_json in courses_for_degree_json.items(): 
            # pprint(course_json)
            add=True   
            to_search_list=to_search.split(" ")
            for to_search_str in to_search_list:
                if to_search_str!=" " and to_search_str!="":
                    # print("to_search_str",to_search_str)
                    to_search_list2=to_search_str.split(",")
                    for to_search_str2 in to_search_list2:
                        to_search_str2=to_search_str2.strip().lower()
                        # print("to_search_str2",to_search_str2)
                        if str(course_json).lower().find(to_search_str2)<0:

                            add=False
                            break
                    if not add:
                        break
            if add:
                found_json[key]=course_json
        to_return=""
        if len(found_json)==0:
            return "No courses found to related to "+to_search
        for key,course_json in found_json.items():
            to_return=to_return+f'{course_json["id"]}. {course_json["course_name"]}\n'
        return f"Courses related to {to_search}:\n"+to_return


                    


    def proccess_courses_for_student():
        def process_courses(course_list, student_courses):
            # # --- Convert the lists to dicts by course_id so lookup works like JS ---
            # course_list = {c["course_id"]: c for c in course_list}
            # student_courses = {c["course_id"]: c for c in student_courses}

            # ---------------------------------------------------------------------
            # 1. Count passed courses per level
            # ---------------------------------------------------------------------
            levels_json = {}

            for course in student_courses.values():
                grade = course.get("grade")
                if grade and grade != "F":  # student passed
                    course_level = course_list[course["course_id"]]["course_level"]
                    levels_json[course_level] = levels_json.get(course_level, 0) + 1

            # ---------------------------------------------------------------------
            # 2. Determine student level
            # ---------------------------------------------------------------------
            student_level_list = ["Level 4", "Level 5", "Level 6"]
            student_level_index = 0  # start at Level 4
            student_level = student_level_list[student_level_index]

            for level, count in levels_json.items():
                if count >= 4 and student_level <= level:
                    student_level_index += 1
                    if student_level_index < len(student_level_list):
                        student_level = student_level_list[student_level_index]

            # ---------------------------------------------------------------------
            # 3. Get current date
            # ---------------------------------------------------------------------
            now = datetime.now()
            day = now.day
            month = now.month

            # ---------------------------------------------------------------------
            # 4. Buckets
            # ---------------------------------------------------------------------
            to_enroll = {}
            passed = {}
            failed = {}
            other = {}

            # ---------------------------------------------------------------------
            # 5. Semester correctness function
            # ---------------------------------------------------------------------
            def correct_semester(course):
                if 10 <= month <= 12:  # spring
                    return course["spring_semester"] != "no"

                if month == 1 and day < 15:  # spring
                    return course["spring_semester"] != "no"

                if month == 9 and day >= 11:  # spring
                    return course["spring_semester"] != "no"

                if month == 1 and day >= 15:  # summer term or summer_1
                    return not (course["summer_term"] == "no" and course["summer_1"] == "no")

                if 1 < month < 5:  # summer term or summer_1
                    return not (course["summer_term"] == "no" and course["summer_1"] == "no")

                if month == 5 and day < 20:  # summer term or summer_1
                    return not (course["summer_term"] == "no" and course["summer_1"] == "no")

                if month == 5 and day >= 20:  # summer_2
                    return course["summer_2"] != "no"

                if month == 6:  # summer_2
                    return course["summer_1"] != "no"

                # fall
                return course["fall_semester"] != "no"

            # ---------------------------------------------------------------------
            # 6. Classify all courses
            # ---------------------------------------------------------------------
            for course_id, course in course_list.items():
                already = False
                cor_sem = correct_semester(course)

                # Case 1: Student already enrolled the course
                if course_id in student_courses:
                    sc = student_courses[course_id]

                    if sc.get("grade"):
                        # has grade
                        if sc["grade"] == "F":
                            # failed the course
                            bucket = failed if cor_sem else other
                            bucket[course_id] = copy.deepcopy(course)
                            bucket[course_id]["grade"] = "F"
                        else:
                            # passed the course
                            passed[course_id] = copy.deepcopy(course)
                            passed[course_id]["grade"] = sc["grade"]
                        already = True

                    else:
                        # enrolled but no grade
                        to_enroll[course_id] = copy.deepcopy(course)
                        to_enroll[course_id]["enrolled"] = True
                        already = True

                if already:
                    continue

                # Case 2: Not enrolled but wrong semester
                if not cor_sem:
                    other[course_id] = copy.deepcopy(course)
                    continue

                # Case 3: Not enrolled, correct semester → check level and prerequisites
                course_level = course["course_level"]

                if student_level >= course_level or course_level == "-":
                    # check prerequisites
                    prereqs = course.get("prerequisites", {})

                    if not prereqs:
                        to_enroll[course_id] = copy.deepcopy(course)
                    else:
                        passed_all = True
                        for prereq_id in prereqs.keys():
                            if prereq_id not in student_courses:
                                passed_all = False
                                break
                            prereq = student_courses[prereq_id]
                            if not prereq.get("grade") or prereq["grade"] == "F":
                                passed_all = False
                                break

                        if passed_all:
                            to_enroll[course_id] = copy.deepcopy(course)
                        else:
                            other[course_id] = copy.deepcopy(course)
                else:
                    other[course_id] = copy.deepcopy(course)

            # ---------------------------------------------------------------------
            # Return results exactly like JS logic
            # ---------------------------------------------------------------------
            return {
                "student_level": student_level,
                "to_enroll": to_enroll,
                "passed": passed,
                "failed": failed,
                "other": other
            }
        
        degrees_list=Degree.objects.all()#i take the degrees from the database
        
        # I convert the data of the degrees from django to the list in order to pass to javascript
        degrees_json={degree.id:{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list}
        degree=degrees_json[request.user.degree_id]["degree"]
        courses_for_degree=Course.objects.filter(degree=degree)
        
        courses_for_degree_json={str(request.user.degree_id):{course.course_id:{"id":course.id,"course_id":course.course_id,"course_name":course.course_name,"course_description":course.course_description,"degree_id":request.user.degree_id,
                        "degree":course.degree,"course_credits":course.course_credits,"course_level":course.course_level,"course_path":course.course_path,
                        "choose_or_not":course.choose_or_not,"fall_semester":course.fall_semester,
                        "spring_semester":course.spring_semester,"summer_term":course.summer_term,"summer_1":course.summer_1,"summer_2":course.summer_2,"prerequisites":{}} for course in courses_for_degree}}
        # print("courses_for_degree_json",courses_for_degree_json)
        prereq_list=Prerequisites.objects.all()
        for pre in prereq_list:
            if pre.wanted_course_id in courses_for_degree_json[str(request.user.degree_id)]:
                courses_for_degree_json[str(request.user.degree_id)][pre.wanted_course_id]["prerequisites"][pre.prerequisite_course_id]={"id":pre.id,"wanted_course_id":pre.wanted_course_id,"prerequisite_course_id":pre.prerequisite_course_id}
        # print("courses_for_degree_json",courses_for_degree_json)
        student_courses=Grades.objects.filter(student_id=request.user.id)
        if not student_courses.exists():   # preferred check
            student_courses_json={str(request.user.id):{}}
        else:
            student_courses_json={str(request.user.id):{st_course.course_id:{"id":st_course.id,"course_id":st_course.course_id,"student_id":st_course.student_id,"grade":st_course.grade}for st_course in student_courses}}
        from pprint import pprint
        print("\ncourses_for_degree_json")
        # pprint(courses_for_degree_json[list(courses_for_degree_json.keys())[0]])
        print(courses_for_degree_json.keys())
        # print("\nstudent_courses_json")
        # pprint(student_courses_json)
        return process_courses(courses_for_degree_json[str(request.user.degree_id)], student_courses_json[str(request.user.id)])
    


    questions_answers=[{
                            "question": "hello",
                            "answer": f"Hello {request.user.first_name} {request.user.last_name}"
                        },
                        {
                            "question": "what time is it",
                            "answer": f'Time is {datetime.now().strftime("%H:%M")}'
                        },
                        {
                            "question": "which is my derit id",
                            "answer": f"Your derit id is {request.user.id}"
                        },
                        {
                            "question": "show all derit degrees",
                            "answer": lambda question: "Derit degrees are:\n"+"\n".join([d.degree for d in Degree.objects.all()])
                        },
                        {
                            "question": "who is my degree chairman",
                            "answer": lambda question: "".join(
                                            [f"Your chairman is : {u.first_name} {u.last_name} , email: {u.email}" for u in User.objects.filter(is_superuser=False, is_staff=True, degree_id=request.user.degree_id)]
                                        )
                        },
                        {
                            "question": "how i contact administrators",
                            "answer": lambda question: (
                                        lambda admins: f"There are {admins.count()} Derit administrator(s):\n"
                                        + "\n".join(
                                            [f"{u.first_name} {u.last_name}, email: {u.email}" for u in admins]
                                        )
                                    )(User.objects.filter(is_superuser=True))
                        },
                        {
                            "question": "how many courses i have passed",
                            "answer": lambda question: (
                                        lambda grades: f"You have passed {grades.count()} course(s):\n"
                                        + "\n".join(
                                            [f"{g.course_id} {g.grade}" for g in grades]
                                        )
                                    )(Grades.objects.exclude(Q(grade='F') | Q(grade__isnull=True)).filter(student_id=request.user.id))
                        },
                        {
                            "question": "how many courses i have failed",
                            "answer": lambda question: (
                                        lambda grades: f"You have failed in {grades.count()} course(s):\n"
                                        + "\n".join(
                                            [f"{g.course_id} {g.grade}" for g in grades]
                                        )
                                    )(Grades.objects.exclude( Q(grade__isnull=True)).filter(student_id=request.user.id,grade="F"))
                        },
                        {
                            "question": "what is my total number of course credits",
                            "answer": lambda question: (
                                            lambda total: f"Your total credits are: {total}"
                                        )(
                                            Course.objects.filter(
                                                course_id__in=Grades.objects
                                                .exclude(Q(grade='F') | Q(grade__isnull=True))
                                                .filter(student_id=request.user.id)
                                                .values_list("course_id", flat=True)
                                            ).aggregate(total=Sum("course_credits"))["total"] or 0
                                        )
                        },
                        {
                            "question": "can you recommend some courses for this semester?",
                            "answer": lambda question: f"Here are four courses you can enroll in this semester:\n"+"\n".join(
                                                        [
                                                            f"{cid}, {proccess_courses_for_student()['to_enroll'][cid]['course_name']}"
                                                            for cid in random.sample(
                                                                list(proccess_courses_for_student()["to_enroll"].keys()),
                                                                k=4
                                                            )
                                                        ]
                                                    )
                        },
                        {
                            "question": "Which courses related to <something>",
                            "answer": lambda question: get_courses_that_contains_something(question)
                        }
                                                                
                    ]
    questions=[]
    for question_answer in questions_answers:
        questions.append(question_answer["question"]) 
    if request.method == 'POST':
        def find_best_answer(user_question:str)->str|None:
            user_question=user_question.lower()

            best_question=get_close_matches(user_question,questions,n=1,cutoff=0.6)
            if len(best_question)==0 or best_question==None:
                return f"Sorry I don't know the answer for question:\n{user_question}"
            else:        
                for question_answer in questions_answers:
                    if question_answer["question"]==best_question[0]:
                        if isinstance(question_answer["answer"],str):                                            
                            return question_answer["answer"]
                        else:
                            return question_answer["answer"](user_question)
        data = json.loads(request.body)  # parse JSON
        question = data.get("question")
        # print(question)
        answer=find_best_answer(question)
        return JsonResponse({"answer":answer})

    elif request.method == 'GET':   
        
        return render(request,"chatbot.html",{"questions":json.dumps(questions)})