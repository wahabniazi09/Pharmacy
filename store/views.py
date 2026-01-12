from django.shortcuts import render , redirect , get_object_or_404
from .models import *
from .forms import MedicineForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

from django.http import JsonResponse
import json

def home(request):
    med = Medicines.objects.all()
    context = {'med':med}
    return render(request, 'index.html' , context)

def about(request):
    return render(request, 'about.html')

def add_medicine(request):
    if request.method == 'POST':
        form = MedicineForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MedicineForm()

    return render(request, 'add_medicine.html', {'form': form})

def update_medicine(request,pk):
    medicine = get_object_or_404(Medicines, pk = pk )
    if request.method == 'POST':
        name = request.POST.get('m_name')
        description =request.POST.get('m_dec')
        price = request.POST.get('m_price')
        image = request.FILES.get('m_img')

        medicine.name = name
        medicine.description = description
        medicine.image = image
        medicine.price = price
        medicine.save()
        return redirect('home')
    context = {'medicine':medicine}
    return render(request, 'update_medicine.html', context)

def delete(request, pk):  
    med = get_object_or_404(Medicines, pk=pk)  
    med.delete()
    return redirect('home')

def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'registeration/login.html')


def register_view(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect('login')
    return render(request, 'registeration/register.html')


def logout_view(request):
    logout(request)
    return redirect('home')



# ----------------- CART -----------------
def cart(request):
    if request.user.is_authenticated:
        customer = request.user
        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
    else:
        items = []
        order = {'get_cart_items': 0, 'get_cart_total': 0}

    context = {'items': items, 'order': order}
    return render(request, 'cart.html', context)

# ----------------- UPDATE ITEM -----------------
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt  # For AJAX POST (for testing)
def updateItem(request):
    data = json.loads(request.body)
    productId = data['productid']
    action = data['action']

    customer = request.user
    product = Medicines.objects.get(id=productId)
    order, created = Order.objects.get_or_create(customer=customer, complete=False)
    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)

    if action == 'add':
        orderItem.quantity += 1
    elif action == 'remove':
        orderItem.quantity -= 1

    if orderItem.quantity <= 0:
        orderItem.delete()
    else:
        orderItem.save()

    return JsonResponse({'message': 'Item updated', 'cartItems': order.get_cart_items})

def updateItemanon(request):
    data = json.loads(request.body)
    productId = data['productid']
    action = data['action']
    print('Action:', action)
    print('Product:', productId)
    
    customer = "AnonymousUser"
    product = Medicines.objects.get(id=productId)
    
    order, created = OrderAnon.objects.get_or_create(complete=False)
    orderItem, created = OrderItemAnon.objects.get_or_create(order=order, product=product)
    
    if action == 'add':
        orderItem.quantity = (orderItem.quantity + 1)
    elif action == 'remove':
        orderItem.quantity = (orderItem.quantity - 1)
    
    orderItem.save()
    
    if orderItem.quantity <= 0:
        orderItem.delete()
    
    return JsonResponse("item was added", safe=False)
