from django.shortcuts import render,redirect
# from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login as django_login,logout as django_logout
from django.contrib import messages

from derit_site2.models import Degree,CustomUser as User   # import the model from the other app

# Create your views here.
def login(request):#sinartisi pou servirei tin kentriki selida tou site
    if request.method=="POST":
        #I take the data from POST
        username=request.POST["username"]
        password=request.POST["password"]
        user=authenticate(request,username=username,password=password)
        if user is not None:#an ta stoixeia pou postare o user einai sosta
            django_login(request,user)
            messages.success(request,f"Welcome {username}")
            return redirect("/")
        else:
            messages.error(request,"Invalid username or password")
            return redirect("/accounts/login")

    elif request.method=="GET":
        return render(request,"login.html")
    
def logout(request):#sinartisi pou servirei tin kentriki selida tou site
    messages.success(request,f"{request.user.username} logout sucessfully")
    django_logout(request)
    #NEW    
    #i empty the session, it means i empty the shopping cart
    request.session.flush()
    return redirect("/")


def register(request):#sinartisi pou servirei tin kentriki selida tou site
    if request.method=="POST": 
        #I take the data from POST
        username=request.POST["username"]
        password=request.POST["password"]
        first_name=request.POST["first_name"]
        last_name=request.POST["last_name"]
        email=request.POST["email"]
        usertype=request.POST["usertype"]
        try:
            degree_id=request.POST["degree"]
        except:
            degree_id=0
        if User.objects.filter(username=username).exists():#iparxei idi to username
            messages.error(request,"username already exists.")
            return redirect("/accounts/register")
        elif User.objects.filter(email=email).exists():
            messages.error(request,"email already exists.")
            return redirect("/accounts/register")
        else:#ola pigan kala ton grafoume stin database
            if usertype=="admin":
                user=User.objects.create_user(username=username,password=password,email=email,first_name=first_name,last_name=last_name,degree_id=0,is_superuser=1,is_staff=1)  
            elif usertype=="chairman":
                user=User.objects.create_user(username=username,password=password,email=email,first_name=first_name,last_name=last_name,degree_id=degree_id,is_superuser=0,is_staff=1)
            else:
                user=User.objects.create_user(username=username,password=password,email=email,first_name=first_name,last_name=last_name,degree_id=degree_id,is_superuser=0,is_staff=0)
            user.save()
            messages.success(request,f"User created succesfully with username : {username}")
            return redirect("/accounts/users")

    elif request.method=="GET":
        degrees_list=Degree.objects.all()#i take the degrees from the database
    
        # I convert the data of the degrees from django to the list in order to pass to javascript
        degrees=[{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list]

        return render(request,"register.html",{"unique_degrees":degrees})

def users(request):
    degrees_list=Degree.objects.all()#i take the degrees from the database
    
    # I convert the data of the degrees from django to the list in order to pass to javascript
    degrees=[{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list]
    users=User.objects.all()
    return render(request,"users.html",{"users":users,"unique_degrees":degrees})

def deleteuser(request,id):#function that serves the emphasis page of the site
    if request.method == 'GET':
        user_by_id=User.objects.get(id=id)#get emphasis by id
        messages.success(request,f"User ({user_by_id.username}) deleted successfully")
        user_by_id.delete()
        return redirect("users")

def updateuser(request,id):
    user_by_id=User.objects.get(id=id)#get emphasis by id
    # print("user_by_id",user_by_id.is_superuser)
    if request.method == 'POST':
        username=request.POST["username"]
        password=request.POST["password"]
        first_name=request.POST["first_name"]
        last_name=request.POST["last_name"]
        email=request.POST["email"]
        try:
            usertype=request.POST["usertype"]
        except:
            if request.user.is_superuser==1 and request.user.is_staff==1:
                usertype="admin"
            elif request.user.is_superuser==0 and request.user.is_staff==1:
                usertype="chairman"
            else:
                usertype="student"
        try:
            degree_id=request.POST["degree"]
        except:
            degree_id=request.user.degree_id
        user_by_id.username=username
        if password!="":
            user_by_id.set_password(password)
        user_by_id.first_name=first_name
        user_by_id.last_name=last_name
        user_by_id.email=email
        
        if usertype=="admin":
            user_by_id.is_superuser=1
            user_by_id.is_staff=1
            user_by_id.degree_id=0
            
        elif usertype=="chairman":
            user_by_id.is_superuser=0
            user_by_id.is_staff=1
            user_by_id.degree_id=degree_id
            
        else:
            user_by_id.is_superuser=0
            user_by_id.is_staff=0
            user_by_id.degree_id=degree_id
            

        user_by_id.save()    
        messages.success(request, f'User ({username}) update successfully !!')
        if request.user.is_superuser==1 and request.user.is_staff==1:
            return redirect("users")
        else:
            return redirect("home")
    elif request.method == 'GET':
        degrees_list=Degree.objects.all()#i take the degrees from the database
        
        # I convert the data of the degrees from django to the list in order to pass to javascript
        degrees=[{"id":degree.id,"degree":degree.degree,"degree_description":degree.degree_description} for degree in degrees_list]
        return render(request,"register.html",{"user_by_id":user_by_id,"unique_degrees":degrees})  