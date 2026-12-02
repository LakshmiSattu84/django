from django.contrib import admin
from .models import Employee, Job

# Register your models here.

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'gender', 'date_joined']

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['name']
