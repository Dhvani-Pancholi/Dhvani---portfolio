from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *


# Create your views here.

def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        contact = Contact(name=name, email=email, message=message)
        contact.save()
        return redirect('success')
    return render(request, 'index.html')

def success(request):
    return render(request, 'success.html')