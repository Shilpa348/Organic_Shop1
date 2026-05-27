from django.shortcuts import render,redirect
from django.http import request
from .models import User,Products
from .forms import UserForm,ProductsForm
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import PermissionRequiredMixin,LoginRequiredMixin
from django.contrib.auth import authenticate,login
from django.contrib.auth.forms import UserCreationForm
# Create your views here.

#Basic function based view
def loginpage(request):#sami,samitha@123,harish,best@123
    message=""
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("products")
        else:
            message = "Invalid username or password"

    return render(request, "login.html", {"message": message})

def createUser(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'createuser.html', {'form': form})

# def createUser(request):
#     if request.method=='POST':
#         user=UserForm(request.POST)
#         if user.is_valid():
#             user.save()
#             return redirect('login')
#         else:
#             print(user.errors)
#     else:
#         user=UserForm()
#     return render(request,'createuser.html',{'form':user})


class productsList(LoginRequiredMixin,ListView):
    model=Products
    template_name='products.html'
    context_object_name='products'

class productsDetails(LoginRequiredMixin,DetailView):
    model=Products
    template_name='productsdescription.html'
    context_object_name='product'

class createProduct(LoginRequiredMixin,CreateView):
    form_class=ProductsForm
    template_name='createproduct.html'
    context_object_name='product'
    success_url='/products/'
    
class updateProduct(LoginRequiredMixin,PermissionRequiredMixin,UpdateView):
    queryset=Products.objects.all()
    form_class=ProductsForm
    template_name='createproduct.html'
    context_object_name='product'
    success_url=reverse_lazy('products')
    permission_required = 'myshopapp.change_products'

# class deleteProduct(DeleteView):
#     form_class=ProductsForm
#     template_name='createproduct.html'
#     context_object_name='product'
#     success_url='/products/'

