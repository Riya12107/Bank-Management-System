🏦 Bank Management System

A secure and user-friendly Bank Management System developed using Django and MySQL. The application provides separate portals for Admin, Manager, and Customer, enabling efficient banking operations through role-based access.

📌 Project Overview

This project is a web-based banking management system designed to simplify bank operations while maintaining security and role-based access control. Each user role has its own dashboard with dedicated features to manage banking activities efficiently.

Features

🔐 Authentication & Authorization

Secure Login and Registration
Role-based Authentication
Separate Login for:
Admin
Manager
Customer
Password Encryption
👨‍💼 Admin Portal

Dashboard Overview
Manage Managers
Manage Customers
Approve Registration Requests
View All Users
Monitor System Activities
👨‍💼 Manager Portal

Dashboard
View Branch Customers
Manage Customer Details
Approve Customer Accounts
Update Customer Information
👤 Customer Portal

Personal Dashboard
View Profile
Account Details
Passbook
Transaction History
Update Profile Information
🛠️ Tech Stack

Frontend

HTML5
CSS3
Backend

Python
Django
Database

MySQL
📂 Project Structure

Bank-Management-System/
│
├── bankproject/
├── bankapp/
├── templates/
├── static/
├── db.sqlite3 / MySQL
├── manage.py
└── README.md
🔒 Security Features

Role-Based Access Control (RBAC)
Secure Authentication
Password Hashing
Session Management
Protected Dashboards
📸 Modules

User Registration
User Login
Admin Dashboard
Manager Dashboard
Customer Dashboard
Customer Management
Account Management
Passbook
Transaction History
Profile Management
Installation

Clone the Repository

git clone https://github.com/Hasti2401/bank-management-system.git
Navigate to Project

cd bank-management-system
Create Virtual Environment

python -m venv venv
Activate Virtual Environment

Windows

venv\Scripts\activate
Linux / Mac

source venv/bin/activate
Install Dependencies

pip install -r requirements.txt
Configure Database

Update your MySQL credentials inside:

settings.py
Run Migrations

python manage.py makemigrations
python manage.py migrate
Start Server

python manage.py runserver
Open your browser and visit:

http://127.0.0.1:8000/
📖 Future Enhancements

Online Fund Transfer
Loan Management
ATM Card Requests
Email Notifications
Mobile Banking Integration
Two-Factor Authentication
PDF Passbook Download
👨‍💻 Developer

Hasti Trambadiya

GitHub:https://github.com/Riya12107
LinkedIn:www.linkedin.com/in/riya-kapadiya
📄 License

This project is developed for educational and learning purposes.

⭐ If you like this project

Give this repository a ⭐ on GitHub and support the project!
