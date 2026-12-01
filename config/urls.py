from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from crm import views,api
router=DefaultRouter()
for name,cls in [('services',api.Services),('projects',api.Projects),('tasks',api.Tasks),('bookings',api.Bookings),('invoices',api.Invoices)]: router.register(name,cls,basename=name)
urlpatterns=[path('',views.home,name='home'),path('admin/',admin.site.urls),path('accounts/',include('django.contrib.auth.urls')),path('register/',views.register,name='register'),path('portal/',views.portal,name='portal'),path('book/',views.book,name='book'),path('projects/<int:pk>/',views.project_detail,name='project'),path('tasks/<int:pk>/update/',views.task_update,name='task_update'),path('documents/<int:pk>/',views.download,name='download'),path('invoices/<int:pk>/pdf/',views.invoice,name='invoice'),path('notifications/read/',views.read_notifications,name='read_notifications'),path('api/',include(router.urls)),path('api/token/',TokenObtainPairView.as_view()),path('api/token/refresh/',TokenRefreshView.as_view())]
