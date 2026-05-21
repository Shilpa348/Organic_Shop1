from django.shortcuts import render,redirect
from django.http import request
from .models import User,Products
from .forms import UserForm
from django.views.generic import ListView
# Create your views here.

#Basic function based view
def loginpage(request):
    message=""
    if request.method=='POST':
        name=request.POST.get('username')
        password=request.POST.get('password')
        print('name',name)
        print('password',password)
        try:
            userdetails=User.objects.get(name=name)
            print(userdetails.name)
            print(userdetails.password)
            if userdetails.password==password:
                return redirect('products')
            else:
                message='Enter Correct Password'
        except User.DoesNotExist:
            print('i am here')
            message='User Not Found'
    return render(request,'login.html',{'message':message})

def createUser(request):
    if request.method=='POST':
        user=UserForm(request.POST)
        if user.is_valid():
            user.save()
            return redirect('login')
        else:
            print(user.errors)
    else:
        user=UserForm()
    return render(request,'createuser.html',{'form':user})


class productsList(ListView):
    model=Products
    template_name='products.html'
    context_object_name='products'

    

