
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required
from random import randint
# Create your views here.
@login_required
def Guess_app(req):
    if req.method=='POST':
         comp=randint(1,100)
         user=int(req.POST.get('guess'))
         print(comp,user)
         if comp==user:
             state=1
             return render(req,'guess.html',{'n':state})
         else:
             
             state=0
             return render(req,'guess.html',{'n':state})
    return render(req,'guess.html')

def login_page(req):
    if req.method == 'POST':
        username = req.POST.get('user')
        password = req.POST.get('passw')
        print(username,password)
        user = authenticate(username=username, password=password)
        print("AUTH USER:", user) 

        if user is not None:
            login(req, user)
            return redirect('guess')

        print("LOGIN FAILED")
        return redirect('log')
    return render(req, 'login.html')

def register(req):
    if req.method=='POST':
        username = req.POST.get('user')
        password = req.POST.get('passw')

        user=User.objects.create_user(username=username,password=password)
        user.save()
        return redirect('log')
    return render(req, 'register.html')