from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Sum
from datetime import date
from .models import Customer, Product, Order

def is_admin(user):
    return user.is_superuser

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

# -------- Customers CRUD --------
@login_required
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'customers/list.html', {'customers': customers})

@user_passes_test(is_admin)
def customer_create(request):
    if request.method == 'POST':
        Customer.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone']
        )
        return redirect('customer_list')
    return render(request, 'customers/form.html')

@user_passes_test(is_admin)
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.name = request.POST['name']
        customer.email = request.POST['email']
        customer.phone = request.POST['phone']
        customer.save()
        return redirect('customer_list')
    return render(request, 'customers/form.html', {'customer': customer})

@user_passes_test(is_admin)
def customer_delete(request, pk):
    Customer.objects.filter(pk=pk).delete()
    return redirect('customer_list')

# -------- Products CRUD --------
@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/list.html', {'products': products})

@user_passes_test(is_admin)
def product_create(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            price=request.POST['price']
        )
        return redirect('product_list')
    return render(request, 'products/form.html')

# -------- Orders & Reports --------
@login_required
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'orders/list.html', {'orders': orders})

@login_required
def reports(request):
    today_sales = Order.objects.filter(created_at=date.today()).count()
    monthly_sales = Order.objects.count()
    return render(request, 'reports.html', {
        'today_sales': today_sales,
        'monthly_sales': monthly_sales
    })
