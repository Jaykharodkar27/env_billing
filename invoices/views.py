from django.shortcuts import render
from  django.shortcuts import render
from .models import Invoice
from django.shortcuts import render

def home(request):
    return render(request, 'base.html')

def create_invoice(request):
    Invoice.objects.create(                 #Invoice is model and objects is manager and create is method to create new invoice.
        customer_name = 'Pankaj Tripathi',
        invoice_number = 'INV-001',
        amount = 15000.00,
        is_paid = False
    )
    return render(request, 'invoice_list.html',{})  #{} is empty dictionary because we are not passing any data to the template.

#fetch
def show_one_invoice(request):
    invoice = Invoice.objects.get(invoice_number = 'INV-001')   #get is the ORM method to fetch data & donot use get for multiple records because it will throw error if multiple records are found.
    data ={
        'invoice':invoice
    }
    return render(request,'invoice_detail.html',data)

#filter
def show_unpaid_invoices(request):
    unpaid_invoices = Invoice.objects.filter(is_paid = False)

    data ={
        'unpaid_invoices': unpaid_invoices
    }
    return render(request,'invoice_detail.html',data)

def mark_as_paid(request):
    Invoice.objects.filter(invoice_number = 'INV-001').update(is_paid = True)  #update is the ORM method to update data

    all_invoices = Invoice.objects.filter(is_paid = False)
    data ={
        'all_invoices': all_invoices
    }
    return render(request,'invoice_detail.html',data)

def show_invoices(request):
    data ={
        'customer_name':"Jay",
        'invoice_total':2000,
        }
    return render(request, "cust_name.html",data)