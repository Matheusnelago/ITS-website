from django.shortcuts import render, HttpResponse
from django.template import loader
from django.shortcuts import get_object_or_404, render
from .models import DriverLogin



# Create your views here.
def home(request):

    return render(request, 'myapphtml/home.html')

def index(request):
    return render(request, 'myapphtml/index.html')

def about(request):

    items = DriverLogin.objects.all()
    return render(request, 'myapphtml/about.html', {'driver': items})

def services(request):
    return render(request, 'myapphtml/services.html')

def contact(request):
    return render(request, 'myapphtml/contact.html')
