from difflib import get_close_matches

from models import Degree,Course,Prerequisites,Emphasis,CourseEmphasis,Grades,CustomUser as User
degrees_list=Degree.objects.all()
print(degrees_list)