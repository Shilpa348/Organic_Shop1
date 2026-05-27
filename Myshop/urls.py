"""
URL configuration for Myshop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myshopapp import views
from myshopapp.views import productsList,productsDetails,createProduct,updateProduct
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.loginpage,name='login'),
    path('createuser/',views.createUser,name='createuser'),
    path('products/',productsList.as_view(),name='products'),
    path('productsdesc/<int:pk>',productsDetails.as_view(),name='productdetails'),
    path('createproduct/',createProduct.as_view(),name='createproduct'),
    path('updateproduct/<int:pk>',updateProduct.as_view(),name='updateproduct'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
