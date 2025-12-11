from django.shortcuts import render
from apps.models import student
from apps.form import studentform
def home(request):
    stud = student.objects.all()
    return render(request,'appfile/sample.html',{'s':stud})

def forms(request):
    form = studentform()
    if request.method == "POST":
        form = studentform(request.POST)
        if form.is_valid():
            form.save()

    
    
    return render(request,'appfile/form.html',{'form':form})