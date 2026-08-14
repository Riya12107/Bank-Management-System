from itertools import count

from django.shortcuts import render,redirect
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password

from bankapp import admin
from .models import Transaction, register,branch
from django.contrib.auth.hashers import check_password
import random as random
# Create your views here.
def register_view(request):
    if request.method == 'POST':
        full_name = request.POST['full_name']
        username = request.POST['username']
        account_number = request.POST['account_number']
        email = request.POST['email']
        phone = request.POST['phone']
        role = request.POST['role']
        branch = request.POST['branch']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        balance = random.uniform(10000, 10000000)

        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        if register.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        if register.objects.filter(account_number=account_number).exists():
            return render(request, 'register.html', {'error': 'Account number already exists'})

        user = register(username=username, account_number=account_number, email=email, password=make_password(password),full_name=full_name, phone=phone, role=role, branch=branch, balance=balance)

        if user.role == 'admin':
            admin_count = register.objects.filter(
                role='admin',
                isapproved=True).count()
            
            if admin_count == 0:
                user.isapproved = True
            else:
                user.isapproved = False
        

        user.save()
        return redirect('login')
    else:

        return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        account_number = request.POST['account_number']
        password = request.POST['password']
        role = request.POST['role']


        try:
            user = register.objects.get(username=username, account_number=account_number,
                                         role=role)


            if check_password(password, user.password):

                request.session['username'] = user.username
                request.session['role'] = user.role     
                request.session['account_number'] = user.account_number

                if role == 'admin' and not user.isapproved:
                    return render(request, 'login.html', {'error': 'Admin account is not approved yet. Please wait for approval.'})
                if user.role != role:
                    return render(request, 'login.html', {'error': 'Invalid role for the given username'})

                if role == 'customer':
                    return redirect('customer_home')  # Redirect to customer dashboard
                elif role == 'manager':
                    return redirect('manager_home')  # Redirect to manager dashboard
                elif role == 'admin':
                    return redirect('admin_home')  # Redirect to admin dashboard
            else:
                return render(request, 'login.html', {'error': 'Invalid username or password'})
            
        except register.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid username or password'})
        
    return render(request, 'login.html')


def customer_home(request):

    username=request.session.get('username')
    if not username:
        return redirect('login')
    
    customer = register.objects.get(username=username)
 
    return render(request, 'customer_home.html',
                  {'customer': customer}
                  )

def passbook_view(request):
    customer=register.objects.get(username=request.session['username'])
    credit=random.uniform(1.00, 100000.00)
    debit=random.uniform(1.00, 100000.00)
    
    if not customer:
        return redirect('login')
    

    transactions = Transaction.objects.filter(customer=customer).order_by('-date')
    user=Transaction(customer=customer, credit=credit, debit=debit, balance=customer.balance)
    user.save()

    return render(request, 'passbook.html',
                   {'transactions': transactions}
                   )

def manager_view(request):
    manager_id = request.session.get('username')
    manager = register.objects.get(username=manager_id,role='manager')

    
    customer = register.objects.filter(role='customer',branch=manager.branch)
    
    return render(request, 'manager_home.html', {'customer': customer, 'manager': manager})

def admin_view(request):
    admin= register.objects.filter(role='admin')
    
    branch_data = []
    for branch_name, _ in register.BRANCH_CHOICES:
       
        count = register.objects.filter(role='customer', branch=branch_name).count()
        branch_data.append({'branch_name': branch_name, 'customer_count': count})
    pending_admins = register.objects.filter(
        role='admin',
        isapproved=False
    )

    context = {
        'admin': admin,
        'branch_data': branch_data,
        'pending_admins': pending_admins,
    }
    return render(request, 'admin_home.html', context)

# def approve_request(request):
#     pending_admins = register.objects.filter(role='admin', isapproved=False,admin_request=True)
#     return render(request, 'approve_request.html', {'pending_admins': pending_admins})
def approve_request(request):
    pending_admins = register.objects.filter(
        role='admin',
        isapproved=False
    )

    return render(
        request,
        'approve_request.html',
        {'pending_admins': pending_admins}
    )

def approve_admin(request, admin_id):
    admin_user = register.objects.get(id=admin_id)

    admin_user.isapproved = True
    admin_user.save()

    return redirect('approve_request')
