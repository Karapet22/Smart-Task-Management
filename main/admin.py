from django.contrib import admin
from .models import Student, Contacts

# admin.site.register(Student)

@admin.register(Student)
class StudentModelAdmin(admin.ModelAdmin):
    list_display = ["id", "Name", "SurName"]
    list_display_links = ["id", "Name", "SurName"]
    
@admin.register(Contacts)
class ContactsModelAdmin(admin.ModelAdmin):
    list_display = ["Last_Name", "First_Name", "Email", "Password", "Again_Password"]
    list_display_links = ["Last_Name", "First_Name", "Email", "Password", "Again_Password"]
