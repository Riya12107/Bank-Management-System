"""
URL configuration for bank_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include

from bankapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('customer_home/', views.customer_home, name='customer_home'),
    path('passbook/', views.passbook_view, name='passbook'),
    path('manager_home/', views.manager_view, name='manager_home'),
    path('admin_home/', views.admin_view, name='admin_home'),
    path(
        'approve_request/',
        views.approve_request,
        name='approve_request'
    ),
    path(
        'approve/<int:admin_id>/',
        views.approve_admin,
        name='approve_admin'
    )
]

