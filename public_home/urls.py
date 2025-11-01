from django.urls import path
from . import views
urlpatterns = [
    path('',views.public_home, name='public_home'),
    path('create_tenant/',views.create_tenant, name='create_tenant'),
    path('enter_tenant/',views.enter_tenant,name="enter_tenant")
]
