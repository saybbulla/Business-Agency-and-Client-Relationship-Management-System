from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.http import FileResponse,HttpResponseForbidden
from django.views.decorators.http import require_POST
from django.db.models import Q,Sum,Count
from django.core.exceptions import PermissionDenied
from io import BytesIO
from reportlab.pdfgen import canvas
from .models import *
from .forms import *

def manager(u): return u.is_superuser or (u.is_staff and u.role=='admin')
def projects(u):
    if manager(u): return Project.objects.all()
    if u.role=='employee': return Project.objects.filter(employees=u)
    return Project.objects.filter(client=u)
def tasks(u):
    q=Task.objects.filter(project__in=projects(u))
    return q.filter(assignee=u) if u.role=='employee' and not manager(u) else q

def home(request):
    form=EnquiryForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        form.save(); messages.success(request,'Your enquiry was received.'); return redirect('/#contact')
    return render(request,'crm/home.html',{'form':form,'services':Service.objects.filter(active=True)})
def register(request):
    form=RegisterForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        u=form.save(); login(request,u); return redirect('portal')
    return render(request,'crm/form.html',{'form':form,'title':'Create client account'})
@login_required
def portal(request):
    u=request.user; p=projects(u); t=tasks(u); b=Booking.objects.all() if manager(u) else Booking.objects.filter(client=u)
    if u.role=='employee' and not manager(u): b=Booking.objects.none()
    inv=Invoice.objects.filter(project__in=p) if manager(u) or u.role=='client' else Invoice.objects.none()
    counts=p.aggregate(total=Count('id'),done=Count('id',filter=Q(status='done')),progress=Count('id',filter=Q(status='progress')))
    search=request.GET.get('q',''); status=request.GET.get('status','')
    if search: p=p.filter(Q(name__icontains=search)|Q(description__icontains=search))
    if status in dict(STATUS): p=p.filter(status=status)
    return render(request,'crm/portal.html',{'projects':p,'tasks':t,'bookings':b,'invoices':inv,'counts':counts,'revenue':inv.filter(paid=True).aggregate(total=Sum('amount'))['total'] or 0,'notifications':Notification.objects.filter(recipient=u).order_by('-created')[:30],'manager':manager(u),'statuses':STATUS})
@login_required
def book(request):
    if request.user.role!='client' or manager(request.user): raise PermissionDenied
    form=BookingForm(request.POST or None)
    if request.method=='POST' and form.is_valid():
        b=form.save(commit=False); b.client=request.user; b.save()
        Notification.objects.create(recipient=request.user,message='Service request submitted.')
        for u in User.objects.filter(Q(is_superuser=True)|Q(is_staff=True,role='admin')): Notification.objects.create(recipient=u,message=f'New service request #{b.pk}')
        return redirect('portal')
    return render(request,'crm/form.html',{'form':form,'title':'Request a service'})
@login_required
def project_detail(request,pk):
    p=get_object_or_404(projects(request.user),pk=pk)
    form=DocumentForm(request.POST or None,request.FILES or None)
    if request.method=='POST' and form.is_valid():
        d=form.save(commit=False); d.project=p; d.uploaded_by=request.user; d.save(); return redirect('project',pk=pk)
    return render(request,'crm/project.html',{'project':p,'form':form,'documents':Document.objects.filter(project=p),'tasks':tasks(request.user).filter(project=p)})
@login_required
def task_update(request,pk):
    if not (manager(request.user) or request.user.role=='employee'): raise PermissionDenied
    t=get_object_or_404(tasks(request.user),pk=pk); form=TaskStatusForm(request.POST or None,instance=t)
    if request.method=='POST' and form.is_valid():
        form.save(); Notification.objects.create(recipient=t.project.client,message=f'Task {t.title[:100]} updated to {t.get_status_display()}'); return redirect('portal')
    return render(request,'crm/form.html',{'form':form,'title':'Update task status'})
@login_required
def download(request,pk):
    d=get_object_or_404(Document,pk=pk,project__in=projects(request.user))
    return FileResponse(d.file.open('rb'),as_attachment=True,filename=d.file.name.split('/')[-1])
@login_required
def invoice(request,pk):
    if not (manager(request.user) or request.user.role=='client'): raise PermissionDenied
    i=get_object_or_404(Invoice,pk=pk,project__in=projects(request.user)); buf=BytesIO(); c=canvas.Canvas(buf)
    c.setFont('Helvetica-Bold',22); c.drawString(50,780,'Business Agency | Invoice')
    c.setFont('Helvetica',12)
    for n,line in enumerate([f'Invoice #{i.pk}',f'Client: {i.project.client.username}',f'Project: {i.project.name}',f'Amount (INR): {i.amount}',f'Due: {i.due}',f'Status: {"Paid" if i.paid else "Unpaid"}']): c.drawString(50,735-n*28,line[:110])
    c.save(); buf.seek(0); return FileResponse(buf,as_attachment=True,filename=f'invoice-{i.pk}.pdf')
@login_required
@require_POST
def read_notifications(request):
    Notification.objects.filter(recipient=request.user).update(read=True); return redirect('portal')
