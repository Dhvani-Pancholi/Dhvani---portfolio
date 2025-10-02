from django.contrib import admin
from .models import  *

# Register your models here.

class Contactadmin(admin.ModelAdmin):
    list_display =['name','email','message','submitted_at']
    
admin.site.register(Contact,Contactadmin)