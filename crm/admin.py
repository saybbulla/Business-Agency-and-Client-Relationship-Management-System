from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *
@admin.register(User)
class AccountAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('Business profile',{'fields':('role','company','phone')}),)
    list_filter = UserAdmin.list_filter + ('role',)
    search_fields = ('username','email','company','first_name','last_name')
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name','client','status','deadline')
    list_filter = ('status',)
    search_fields = ('name','client__username')
    filter_horizontal = ('employees',)
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title','project','assignee','status','priority','deadline')
    list_filter = ('status','priority')
    search_fields = ('title','project__name','assignee__username')
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('client','service','status','created')
    list_filter = ('status',)
    search_fields = ('client__username','service__name')
@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id','project','amount','due','paid')
    list_filter = ('paid',)
admin.site.register([Service,Document,Notification,Enquiry])
