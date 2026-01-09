from django.contrib import admin
from .models import Product

admin.site.register(Product)
admin.site.site_header = "Product Management System"
admin.site.site_title = "Admin Panel"
admin.site.index_title = "Welcome Admin"
