"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from invoices import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('home/', views.home, name='home'),
    path ('cust_name/', views.show_invoices, name='customer_name'),
    path('create_invoice/', views.create_invoice, name='create_invoice'),
    path('show_one_invoice/', views.show_one_invoice, name='show_one_invoice'),
    path('show_unpaid_invoices/', views.show_unpaid_invoices, name='show_unpaid_invoices'),
    path('mark_as_paid/', views.mark_as_paid, name='mark_as_paid'),
path('all_invoices/', views.show_invoices, name='all_invoices'),]
