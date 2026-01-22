from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Sum
from django.contrib.auth.models import User
from .models import Product, Order, OrderItem
from .forms import UserRegisterForm, ProductForm

# دالة فحص: هل المستخدم مدير؟ (للأمان ومنع الثغرات)
def is_admin(user):
    return user.is_authenticated and user.is_staff

# ==================== واجهة الزوار ====================

def home(request):
    products = Product.objects.filter(is_featured=True)
    return render(request, 'home.html', {'products': products})

def shop(request):
    products = Product.objects.all()
    return render(request, 'products/list.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/detail.html', {'product': product})

# ==================== الحسابات (Auth) ====================

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'auth/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

# ==================== السلة والدفع ====================

@login_required(login_url='login')
def cart(request):
    order, created = Order.objects.get_or_create(user=request.user, complete=False)
    items = order.orderitem_set.all()
    context = {'items': items, 'order': order}
    return render(request, 'cart.html', context)

@login_required(login_url='login')
def add_to_cart(request, pk):
    product = get_object_or_404(Product, id=pk)
    order, created = Order.objects.get_or_create(user=request.user, complete=False)
    order_item, created = OrderItem.objects.get_or_create(order=order, product=product)
    if not created:
        order_item.quantity += 1
        order_item.save()
    return redirect('cart')

@login_required(login_url='login')
def checkout(request):
    order, created = Order.objects.get_or_create(user=request.user, complete=False)
    if request.method == 'POST':
        order.complete = True
        order.save()
        return render(request, 'checkout_success.html')
    return render(request, 'checkout.html', {'order': order, 'items': order.orderitem_set.all()})

# ==================== لوحة التحكم (Dashboard CRUD) ====================

@user_passes_test(is_admin, login_url='login')
def dashboard_index(request):
    total_revenue = Order.objects.filter(complete=True).aggregate(Sum('orderitem__product__price'))['orderitem__product__price__sum'] or 0
    new_orders = Order.objects.filter(complete=False).count()
    products_count = Product.objects.count()
    recent_orders = Order.objects.filter(complete=True).order_by('-id')[:5]
    
    context = {
        'total_revenue': total_revenue,
        'new_orders': new_orders,
        'products_count': products_count,
        'recent_orders': recent_orders,
    }
    return render(request, 'dashboard/index.html', context)

@user_passes_test(is_admin)
def dashboard_products(request):
    products = Product.objects.all()
    return render(request, 'dashboard/products.html', {'products': products})

@user_passes_test(is_admin)
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard_products')
    else:
        form = ProductForm()
    return render(request, 'dashboard/product_form.html', {'form': form, 'title': 'إضافة منتج جديد'})

@user_passes_test(is_admin)
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('dashboard_products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'dashboard/product_form.html', {'form': form, 'title': 'تعديل المنتج'})

@user_passes_test(is_admin)
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('dashboard_products')

@user_passes_test(is_admin)
def dashboard_users(request):
    users = User.objects.all()
    return render(request, 'dashboard/users.html', {'users': users})

@user_passes_test(is_admin)
def toggle_user_status(request, pk):
    user = get_object_or_404(User, pk=pk)
    if user.is_active:
        user.is_active = False # حظر
    else:
        user.is_active = True # إلغاء حظر
    user.save()
    return redirect('dashboard_users')

@user_passes_test(is_admin)
def dashboard_orders(request):
    orders = Order.objects.all().order_by('-id')
    return render(request, 'dashboard/orders.html', {'orders': orders})