from django.shortcuts import render,redirect
from .models import *
from .forms import *

def Home(request):
    students = Student.objects.all()
    # print(students.values())
    return render(request,"home.html",{'students':students})

def Add(request):
    form = StudentForm()
    if request.method == "POST":
        form = StudentForm(request.POST)
        # print(form["name"].value())
        # print(form["course"].value())
        if form.is_valid():
            form.save()
            return redirect("home")
    return render(request,"add.html",{'form':form})