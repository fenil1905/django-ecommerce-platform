"""
URL configuration for E_shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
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
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from .import views

from .views import checkout_order, create_order, payment_success

urlpatterns = [
    path('admin/', admin.site.urls),
    path('master/',views.Master,name="master"),
    path('',views.Index,name="index"),
    path('signup',views.signup,name='signup'),
    path('accounts/',include('django.contrib.auth.urls')),

    #addto cart
     path('cart/add/<int:id>/', views.cart_add, name='cart_add'),
    path('cart/item_clear/<int:id>/', views.item_clear, name='item_clear'),
    path('cart/item_increment/<int:id>/',
         views.item_increment, name='item_increment'),
    path('cart/item_decrement/<int:id>/',
         views.item_decrement, name='item_decrement'),
    path('cart/cart_clear/', views.cart_clear, name='cart_clear'),
    path('cart/cart-detail/',views.cart_detail,name='cart_detail'),
    
    

    #contact
    path('contact_us',views.Contact_Page,name='Contact_Page'),
    
    
    #checkout
    path('checkout/',views.CheckOut,name='checkout'),

     #order
    path('order/',views.Your_Order,name='order'),
     #product
    path('product/',views.Product_page,name='product'),
     #product detail
    path('product/<int:id>',views.Product_Detail,name='product-detail'),
   
    #search
     path('search/',views.Search,name='search'),
     
      
     path('enquiry_us/',views.Enquiry_page,name='Enquiry_page'),

     #payment
     path("create_order/", create_order, name="create_order"),
     path("payment_success/", payment_success, name="payment_success"),
     path('checkout_form/', checkout_order, name='checkout_order'),
     path('track_order/', views.track_order_view, name='track-order'),
     path('invoice/<int:order_id>/', views.download_invoice, name='download-invoice'),
     path('logout/', views.logout_view, name='logout'),
   
   
     
] + static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

