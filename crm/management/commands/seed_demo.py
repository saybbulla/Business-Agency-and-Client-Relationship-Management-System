from django.core.management.base import BaseCommand
from crm.models import Service
class Command(BaseCommand):
    help='Create sample service catalogue (no default passwords).'
    def handle(self,*args,**kwargs):
        for name,category,price in [('Business Consulting','Strategy',5000),('Digital Marketing','Marketing',12000),('Web Development','Technology',25000),('Brand Strategy','Design',15000)]:
            Service.objects.get_or_create(name=name,defaults={'category':category,'price':price,'description':f'Demonstration {name} package. Contact us for scope.'})
        self.stdout.write(self.style.SUCCESS('Demo services ready.'))
