from django.db import models


# Create your models here.
class register(models.Model):
    full_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100,unique=True)
    account_number = models.CharField(max_length=20, unique=True,null=True,blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('manager', 'Manager'),
        ('admin', 'Admin'),
    ]
    role = models.CharField(max_length=100,default='customer',choices=ROLE_CHOICES)

    BRANCH_CHOICES = [
        ('Ahmedabad', 'Ahmedabad'),
        ('Surat', 'Surat'),
        ('Vadodara', 'Vadodara'),
        ('Rajkot', 'Rajkot'),
        ('Junagadh', 'Junagadh'),
    ]

    branch = models.CharField(max_length=100,default='Ahmedabad',choices=BRANCH_CHOICES)
    password = models.CharField(max_length=100,)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    isapproved = models.BooleanField(default=False)


    def __str__(self):
        return self.username
    
class Transaction(models.Model):
    customer = models.ForeignKey(register, on_delete=models.CASCADE, )
    date = models.DateTimeField(auto_now_add=True)
    credit = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    debit = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


    def __str__(self):
        return f"Transaction from {self.sender.username} to {self.receiver.username} - Amount: {self.amount}"
    

class branch(models.Model):
    branch = models.CharField(max_length=100,choices=register.BRANCH_CHOICES,null=True,blank=True)

    def __str__(self):
        return self.branch