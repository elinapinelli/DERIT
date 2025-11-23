from django.urls import path

from . import views#bazo ta views gia kathe endpoint

urlpatterns=[#pinakas pou tha baloume ola ta endpoints
    path("login/",views.login,name="login"),
    path("register/",views.register,name="register"),
    # path("registerstaff/",views.register_staff,name="registerstaff"),
    path("logout/",views.logout,name="logout"),
    path("users/",views.users,name="users"),
    path("deleteuser/<int:id>/",views.deleteuser,name="deleteuser"),
    path("updateuser/<int:id>/",views.updateuser,name="updateuser"),
]