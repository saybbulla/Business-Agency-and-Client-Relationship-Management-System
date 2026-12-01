from rest_framework import serializers,viewsets,permissions
from .models import Service,Project,Task,Booking,Invoice
from .views import projects,tasks,manager

def serializer(model,fields):
    return type(model.__name__+'Serializer',(serializers.ModelSerializer,),{'Meta':type('Meta',(),{'model':model,'fields':fields})})
class Services(viewsets.ReadOnlyModelViewSet):
    permission_classes=[permissions.AllowAny]
    queryset=Service.objects.filter(active=True)
    serializer_class=serializer(Service,['id','name','category','description','price'])
class Projects(viewsets.ReadOnlyModelViewSet):
    serializer_class=serializer(Project,['id','name','description','deadline','status'])
    def get_queryset(self): return projects(self.request.user)
class Tasks(viewsets.ReadOnlyModelViewSet):
    serializer_class=serializer(Task,['id','project','title','deadline','priority','status'])
    def get_queryset(self): return tasks(self.request.user)
class Bookings(viewsets.ReadOnlyModelViewSet):
    serializer_class=serializer(Booking,['id','service','details','status','created'])
    def get_queryset(self): return Booking.objects.all() if manager(self.request.user) else Booking.objects.filter(client=self.request.user)
class Invoices(viewsets.ReadOnlyModelViewSet):
    serializer_class=serializer(Invoice,['id','project','amount','due','paid'])
    def get_queryset(self):
        u=self.request.user
        return Invoice.objects.filter(project__in=projects(u)) if manager(u) or u.role=='client' else Invoice.objects.none()
