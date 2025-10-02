from django.shortcuts import render, redirect
from django.core.mail import EmailMessage
from .models import *

def index(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        contact = Contact(name=name, email=email, message=message)
        contact.save()

    
        subject = f"New Contact Message from {name}"
        body = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message}"
        from_email = None 
        to_email = ['dhvanipancholi7@gmail.com']  

        email_message = EmailMessage(
            subject=subject,
            body=body,
            from_email=from_email,
            to=to_email,
            reply_to=[email],
        )
        email_message.send(fail_silently=False)

        return redirect('success')
    return render(request, 'index.html')

def success(request):
    return render(request, 'success.html')