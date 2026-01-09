from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product

@login_required
def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


@login_required
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})


@login_required
def add_product(request):
    if not request.user.is_staff:
        return redirect('/')

    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price']
        )
        return redirect('/')

    return render(request, 'product_form.html')


@login_required
def edit_product(request, id):
    if not request.user.is_staff:
        return redirect('/')

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.name = request.POST['name']
        product.price = request.POST['price']
        product.save()
        return redirect('/')

    return render(request, 'product_form.html', {'product': product})


@login_required
def delete_product(request, id):
    if request.user.is_staff:
        Product.objects.filter(id=id).delete()
    return redirect('/')
