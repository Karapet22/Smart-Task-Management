from django.db import models


class Student(models.Model):
    Name = models.CharField(max_length=20)
    SurName = models.CharField(max_length=20)
    
    
def __str__(self):
    return self.name

class Meta:
    verbose_name = "Student"
    verbose_name_plural = "Students"
    
    
class Contacts(models.Model):
    Last_Name = models.CharField(max_length=200)
    First_Name = models.CharField(max_length=200)
    Email = models.EmailField(max_length= 200)
    Password = models.CharField(max_length=12, null=False, default='')
    Again_Password = models.CharField(max_length=12, null=False, default='')
    
    class Meta:
        verbose_name = "Contacts"
        verbose_name_plural = "Contacts"
        
def __str__(self):
    return self.name

    
    
    
    

