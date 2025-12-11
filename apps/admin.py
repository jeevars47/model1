from django.contrib import admin
from apps.models import student
class studentadmin(admin.ModelAdmin):
    list_display = ['sno','sname','ssalary','saddress']

admin.site.register(student,studentadmin)