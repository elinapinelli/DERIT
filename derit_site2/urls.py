from django.urls import path

from . import views#bazo ta views gia kathe endpoint


urlpatterns=[#pinakas pou tha baloume ola ta endpoints
    path("",views.home,name="home"),
    path("about/",views.about,name="about"),
    path('adddegree/', views.adddegree, name='adddegree'),
    path('updatedegree/<int:degree_id>/', views.updatedegree, name='updatedegree'),
    path("degrees/",views.degrees,name="degrees"),
    path('addcourse/', views.addcourse, name='addcourse'),
    path('updatecourse/<int:id>/', views.updatecourse, name='updatecourse'),
    path("courses/",views.courses,name="courses"),
    path("deletecourse/<int:id>/",views.deletecourse,name="deletecourse"),
    path("addemphasis/",views.addemphasis,name="addemphasis"),
    path("deletedegree/<int:id>/",views.deletedegree,name="deletedegree"),
    path("emphasis/",views.emphasis,name="emphasis"),
    path("deleteemphasis/<int:id>/",views.deleteemphasis,name="deleteemphasis"),
    path("updateemphasis/<int:id>/",views.updateemphasis,name="updateemphasis"),
    path("courseenrollment/",views.courseenrollment,name="courseenrollment"),
    path("addgrade/",views.addgrade,name="addgrade"),
    path("updategrade/",views.updategrade,name="updategrade"),
    path("chatbot/",views.chatbot,name="chatbot"),
    ]