from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator

class User(AbstractUser):
    role = models.CharField(max_length=12, choices=[('client','Client'),('employee','Employee'),('admin','Administrator')], default='client')
    company = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=30, blank=True)

class Service(models.Model):
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    active = models.BooleanField(default=True)
    def __str__(self): return self.name

STATUS = [('new','New'),('progress','In progress'),('done','Completed')]
class Booking(models.Model):
    client = models.ForeignKey(User,on_delete=models.PROTECT,related_name='bookings')
    service = models.ForeignKey(Service,on_delete=models.PROTECT)
    details = models.TextField()
    status = models.CharField(max_length=12,choices=STATUS,default='new')
    created = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.client} - {self.service}'

class Project(models.Model):
    name = models.CharField(max_length=150)
    client = models.ForeignKey(User,on_delete=models.PROTECT,related_name='client_projects')
    employees = models.ManyToManyField(User,related_name='assigned_projects',blank=True)
    description = models.TextField()
    deadline = models.DateField()
    status = models.CharField(max_length=12,choices=STATUS,default='new')
    def __str__(self): return self.name

class Task(models.Model):
    project = models.ForeignKey(Project,on_delete=models.CASCADE,related_name='tasks')
    title = models.CharField(max_length=150)
    assignee = models.ForeignKey(User,on_delete=models.PROTECT)
    deadline = models.DateField()
    priority = models.CharField(max_length=10,choices=[('low','Low'),('medium','Medium'),('high','High')],default='medium')
    status = models.CharField(max_length=12,choices=STATUS,default='new')
    def __str__(self): return self.title

class Invoice(models.Model):
    project = models.ForeignKey(Project,on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(0)])
    due = models.DateField()
    paid = models.BooleanField(default=False)
    def __str__(self): return f'Invoice {self.pk}'

class Document(models.Model):
    project = models.ForeignKey(Project,on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    file = models.FileField(upload_to='documents/%Y/%m/')
    uploaded_by = models.ForeignKey(User,on_delete=models.PROTECT)
    def __str__(self): return self.title

class Notification(models.Model):
    recipient = models.ForeignKey(User,on_delete=models.CASCADE)
    message = models.CharField(max_length=250)
    read = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

class Enquiry(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    message = models.TextField()
    status = models.CharField(max_length=12,choices=STATUS,default='new')
    created = models.DateTimeField(auto_now_add=True)
