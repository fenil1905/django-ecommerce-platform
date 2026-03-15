from django.db import models
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
import datetime 
# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=255)

    def __str__(self):
        return self.name;

class Sub_Category(models.Model):
    name=models.CharField(max_length=255)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)

    def __str__(self):
        return self.name;

class Brand(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name;

class Product(models.Model):
    Availibility=(('In Stock','In Stock'),('Out of Stock',"Out of Stock"))
    category=models.ForeignKey(Category,on_delete=models.CASCADE,null=False,default='')
    sub_category=models.ForeignKey(Sub_Category,on_delete=models.CASCADE,null=False,default='')
    brand=models.ForeignKey(Brand,on_delete=models.CASCADE,null=True)
    image=models.ImageField(upload_to='ecommerce/pimg')
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    Availibility=models.CharField(choices=Availibility,null=True,max_length=100)
    date=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name;

class UserCreateForm(UserCreationForm):
    email=forms.EmailField(required=False,label='Email',error_messages={'exists':'This Already exists'})

    class Meta:
        model = User
        fields = ('username','email','password1','password2')


    def __init__(self, *args, **kwargs):
        super(UserCreateForm, self).__init__(*args, **kwargs)
        
        self.fields['username'].widget.attrs['placeholder'] = 'User Name'
        self.fields['email'].widget.attrs['placeholder'] = 'Email'
        self.fields['password1'].widget.attrs['placeholder'] = 'Password'
        self.fields['password2'].widget.attrs['placeholder'] = 'confirm Password'

    def save(self,commit=True):
        User = super(UserCreateForm, self).save(commit=False)
        User.email = self.cleaned_data['email']
        if commit:
            User.save()
        return User
    
def clean_email(self):
    if User.objects.filter(email=self.cleaned_data['email']).exists():
        raise forms.ValidationError(self.fields['email'].error_message['exists'])
    return self.cleaned_data['email']
    
class Contact_us(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    subject=models.CharField(max_length=100)
    phone=models.CharField(max_length=100,default='')
    message=models.TextField()
    

    def __str__(self):
        return self.name;


class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Order Confirmed', 'Order Confirmed'),
        ('Out of Delivery', 'Out of Delivery'),
        ('Delivered', 'Delivered'),
       
    ]
    image=models.ImageField(upload_to='ecommerce/order/image')
    product=models.CharField(max_length=1000,default='')
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    quantity=models.CharField(max_length=5)
    price=models.IntegerField()
    total=models.CharField(max_length=1000,default='')
    address=models.TextField()
    phone=models.CharField(max_length=10)
    pincode=models.CharField(max_length=6)
   
    date=models.DateField(default=datetime.datetime.today)
    complete = models.BooleanField(default=False, null=True, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    transaction_id = models.CharField(max_length=200, null=True, blank=True)
    razor_pay_payment_id = models.CharField(max_length=100,null=True,blank=True)
    razor_pay_order_id = models.CharField(max_length=100,null=True,blank=True)
    razor_pay_payment_signature = models.CharField(max_length=100,null=True,blank=True)
   

    def __str__(self):
        return self.product;


class Enquiry_us(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    message=models.CharField(max_length=100)
        
    def __str__(self):
        return self.name;
        

class Payment_us(models.Model):
    first_name = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    price = models.IntegerField()
    payment_id = models.CharField(max_length=100, blank=True, null=True)

    def _str_(self):
        return f"Payment by {self.first_name}"
    

