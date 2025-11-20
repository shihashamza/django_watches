from django.shortcuts import render
from django.http import HttpResponse
from.models import watch
# Create your views here.  

def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

def details(request):
    return render(request,'details.html')

def watches(request): 
    name= watch.objects.all()
    dict={
        'key':name,
    }
    return render(request,'watch.html',dict)

