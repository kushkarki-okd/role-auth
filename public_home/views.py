from django.shortcuts import render,redirect
from . models import Client ,Domain
from django.db import transaction
NIP_IO_ROOT = "127.0.0.1.nip.io"
# Create your views here.
def public_home(request):
    return render(request,'public_home.html')


def create_tenant(request):
    
    if request.method=='POST':
         Name=request.POST.get('name')
         Email=request.POST.get('email')
         subdomain=request.POST.get('subdomain')
         password=request.POST.get('password')  
 #aagadi subdomain xa vaney enter garney
         if Client.objects.filter(schema_name=subdomain).exists():
             return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")

         with transaction.atomic():
            tenant=Client(schema_name=subdomain, Name=Name,Email=Email,password=password)
            tenant.save()

         Domain.objects.create(
             domain=f"{subdomain}.{NIP_IO_ROOT}",
                tenant=tenant,
                is_primary=True
         )
         return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")
    return render(request,'create_tenant.html')

def enter_tenant(request):
    if request.method=='POST':
     subdomain=request.POST.get('subdomain')
     password=request.POST.get('password')
     password=password
     return redirect(f"http://{subdomain}.{NIP_IO_ROOT}:8000/")
    return render(request ,"enter_tenant.html")