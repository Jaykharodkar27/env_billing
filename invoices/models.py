from django.db import models

class Invoice(models.Model):      #models.model convert the invoice class into a database table.
    customer_name = models.CharField(max_length=200)   #must add max_length with CharField otherwise it will give error. 
    invoice_number = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)   #do not use floatField it will give errror.
    #date_created = models.DateField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    #notes = models.TextField(blank=True)

    def __str__(self):        #this method show the data in string format that help to understand.
        return self.invoice_number      #self.invoice_number means this sspecific invoice number.