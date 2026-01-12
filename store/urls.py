"""
URL configuration for Pharmacy project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path( '' , views.home , name="home"),
    path( 'about/', views.about ,name="about"),
    path('add/', views.add_medicine, name='add_medicine'),
    path('update_medicine/<pk>', views.update_medicine, name='update_medicine'),
    path('delete/<pk>', views.delete, name='delete'),
   path('cart/', views.cart, name='cart'),
    path('update_item/', views.updateItem, name='update_item'),
    path('update_item_anon/', views.updateItemanon, name='update_item_anon'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
