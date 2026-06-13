from django.db import models


# Create your models here.
class register(models.Model):
    full_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100,unique=True)
    account_number = models.CharField(max_length=20, unique=True,null=True,blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    role = models.CharField(max_length=100,default='customer')
    branch = models.CharField(max_length=100,default='Ahmedabad')
    password = models.CharField(max_length=100,)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)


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