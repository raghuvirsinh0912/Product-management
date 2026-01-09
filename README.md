Product Management System (Django)
## Project Description

This is a Django-based Product Management Web Application with role-based access control.
The system supports Admin and User roles. Admins can manage products (CRUD operations), while users can only view product information.

This project is developed as part of a Product Management Assignment.

## Features
## Authentication

Login & Logout functionality
Session-based authentication
Clean custom login page (no Django branding)

User Roles

##Admin
Add new products from homepage
Edit existing products
Delete products
Full CRUD access

User

View product list
View product details
Read-only access

## Pages

Login Page
Homepage (Product List)
Product Details Page
Admin Panel

## Tech Stack

Backend: Python, Django
Frontend: HTML, CSS
Database: SQLite
Authentication: Django Authentication
Version Control: Git & GitHub

## Project Structure
product_management/
 ├── backend/
 │   ├── manage.py
 │   ├── backend/
 │   ├── products/
 │   ├── users/
 │   └── templates/
 │       ├── login.html
 │       ├── home.html
 │       ├── product_detail.html
 │       └── product_form.html
 └── README.md

 Setup Instructions
1️⃣ Clone the Repository
git clone <your-github-repo-link>
cd product_management
2️⃣ Create Virtual Environment
python -m venv venv
Activate:
Windows
venv\Scripts\activate
3️⃣ Install Dependencies
pip install django
4️⃣ Run Migrations
cd backend
python manage.py makemigrations
python manage.py migrate
5️⃣ Create Admin User
python manage.py createsuperuser
6️⃣ Run Server
python manage.py runserver


Open browser:

http://127.0.0.1:8000/

## Login Information

Admin Login:
Use superuser credentials
User Login:
Create users from Django admin panel

How to Use
Login as Admin
Add/Edit/Delete products from homepage
Login as User
View products and product details
Logout safely

✅ Assignment Coverage

✔ Role-based access control
✔ Product CRUD operations
✔ Clean UI
✔ Secure login/logout
✔ Proper project structure

## Future Enhancements
JWT Authentication
Product images
Search & filter
PostgreSQL integration
Improved UI

Author
Raghuvirsinh Jadav
Computer Science Engineering Student

Conclusion

This project demonstrates practical implementation of Django concepts such as authentication, authorization, CRUD operations, and template rendering in a real-world use case.