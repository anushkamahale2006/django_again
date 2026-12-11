from django.contrib import admin
from .models import Member

class MemberAdmmin(admin.ModelAdmin):
    list_display = ("firstname", "lastname")
# Register your models here.
admin.site.register(Member)