from django.shortcuts import render
from django.http import HttpResponse
from .models import products


# Create your views here.
def home(request):
    return HttpResponse('welcome to the product page...')

def demo(request):
    return render(request, 'user_module\home.html')

def amazon_products(request):
    flip_products=products.objects.all()
    context={'selling_products': flip_products}
    return render(request, 'user_module\home.html',context)
