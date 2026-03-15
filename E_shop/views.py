from datetime import timezone
from django.shortcuts import render,redirect,HttpResponse
from app.models import Category,Product,Contact_us,Order,Brand,Enquiry_us,Payment_us # type: ignore
from django.contrib.auth import authenticate,login
from app.models import UserCreateForm # type: ignore
from django.contrib.auth.decorators import login_required
from carton.cart import Cart
from django.contrib.auth.models import User
from django.http import JsonResponse
import razorpay
from django.conf import settings
from django.contrib.auth import logout
from django.shortcuts import redirect




def Master(request):
    return render(request,"master.html")

def Index(request):
    category=Category.objects.all()
    brand=Brand.objects.all()
    brandId=request.GET.get('brand')
    product=Product.objects.all()
    categoryID=request.GET.get('category')
    if categoryID:
        product=Product.objects.filter(sub_category=categoryID).order_by('-id')
    elif brandId:
        product=Product.objects.filter(brand=brandId).order_by('-id')
    else:
        product=Product.objects.all()

    
    context={
        'category':category,
        'product':product,
        'brand':brand,
       
    }
    return render(request,"index.html",context)

def signup(request):
    if request.method == 'POST':
        form = UserCreateForm(request.POST)
        if form.is_valid():
            new_user = form.save()
            new_user = authenticate(
                username = form.cleaned_data['username'],
                password = form.cleaned_data['password1'],
            )
            login(request,new_user)
            return redirect('index')
        
    else:
        form = UserCreateForm()

    context = {
        'form':form,
    }
    return render(request,'registration/signup.html',context)

@login_required(login_url="/accounts/login")
def cart_add(request, id):
    cart = Cart(request.session)
    product = Product.objects.get(id=id)
    cart.add(product=product, price=product.price)
    return redirect("index")


@login_required(login_url="/accounts/login/")
def item_clear(request, id):
    cart = Cart(request.session)
    product = Product.objects.get(id=id)
    cart.remove(product)
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def item_increment(request, id):
    cart = Cart(request.session)
    product = Product.objects.get(id=id)
    cart.add(product=product, price=product.price)
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def item_decrement(request, id):
    cart = Cart(request.session)
    product = Product.objects.get(id=id)
    cart.decrement(product=product)
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def cart_clear(request):
    cart = Cart(request.session)
    cart.clear()
    return redirect("cart_detail")

def logout_view(request):
    logout(request)
    return redirect('login')  # or wherever you want to redirect after logout



@login_required(login_url="/accounts/login/")
def cart_detail(request):
     return render(request, 'cart/cart_detail.html')

def Contact_Page(request):
    if request.method=='POST':
        contact=Contact_us(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            phone=request.POST.get('phone'),
            message=request.POST.get('message'),
        )
        contact.save()    
    return render(request,"contact.html")

def CheckOut(request):
    if request.method == "POST":
        address=request.POST.get('address')
        phone = request.POST.get('phone')
        pincode = request.POST.get('pincode')
        from carton.cart import Cart
        cart = Cart(request.session)
    
        for item in cart.items:
            Order.objects.create(
                image=item.product.image,
                product=item.product.name,
                user=request.user,
                quantity=item.quantity,
                price=item.price,
                total=item.subtotal,
                address=address,
                phone=phone,
                pincode=pincode,
            )
        cart.clear()
        return redirect('order')
    return render(request, 'checkout_form.html')
    

def Your_Order(request):
    uid = request.session.get('_auth_user_id')
    user = User.objects.get(pk=uid)

    # ✅ Get only the logged-in user's incomplete orders
    orders = Order.objects.filter(user=user, complete=False)

    # ✅ Calculate total for only current orders
    total_price = sum(int(order.total) for order in orders)

    context = {
        'order': orders,
        'total_price': total_price  # Send correct total to template
    }
    
    return render(request, 'order.html', context)


def Product_page(request):
    category=Category.objects.all()
    brand=Brand.objects.all()
    brandId=request.GET.get('brand')
    product=Product.objects.all()
    categoryID=request.GET.get('category')
    if categoryID:
        product=Product.objects.filter(sub_category=categoryID).order_by('-id')
    elif brandId:
        product=Product.objects.filter(brand=brandId).order_by('-id')
    else:
        product=Product.objects.all()

    context={
        'category':category,
        'brand':brand,
        'product':product,
    }
    return render(request,'product.html',context)

def Product_Detail(request,id):
    product=Product.objects.filter(id=id).first()

    context={
        'product':product,
    }
    return render(request,'product-detail.html',context)



def Search(request):
    result=request.GET['result']
    product=Product.objects.filter(name__icontains=result)
    context={
        'product':product,
    }
   
    return render(request,'search.html',context)

def Enquiry_page(request):
    if request.method=='POST':
        Enquiry=Enquiry_us(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
           
            phone=request.POST.get('phone'),
            message=request.POST.get('message'),
        )
        Enquiry.save()    
    return render(request,"contact.html")


def Payment_Page(request):
    if(request.method=='POST'):
        Payment = Payment_us(
            fullname=request.POST.get('fullname'),
            emailid=request.POST.get('emailid'),
            price=request.POST.get('price'),
       
    )
        Payment.save()
    return render(request,'payment.html')

razorpay_client = razorpay.Client(auth=(settings.RAZORPAY_KEY, settings.RAZORPAY_SECRET))

def create_order(request):
    if request.method == "GET":
        user = request.user

        # Get only pending orders for the logged-in user
        orders = Order.objects.filter(user=user, complete=False)

        # Calculate total price for the orders
        total_price = sum(int(order.total) for order in orders) * 100  # Convert to paise (1 INR = 100 paise)

        if total_price == 0:
            return JsonResponse({"error": "No pending orders to process"}, status=400)

        # Initialize Razorpay client and create order
        try:
            print("Razorpay Key ID:", settings.RAZORPAY_KEY)  # Just to check if the key is properly being used

            # Create a new order in Razorpay
            payment = razorpay_client.order.create({
                "amount": total_price,
                "currency": "INR",
                "payment_capture": "1"
            })

            print("Razorpay payment order response:", payment)  # Debugging print
            return JsonResponse({
                "id": payment["id"],
                "amount": total_price
            })
        except razorpay.errors.RazorpayError as e:
            print("Razorpay Error:", e)
            # Print the entire error response to understand why it's failing
            print("Full Razorpay Error:", e.args)
            return JsonResponse({"error": f"Error creating Razorpay order: {e.args}"}, status=500)



def payment_success(request):
    payment_id = request.GET.get("payment_id")
    user = request.user
    orders = Order.objects.filter(user=user, complete=False)  # Only pending orders

    # Calculate total price
    total_price = sum(int(order.total) for order in orders)

    # Store payment details in Payment table
    Payment_us.objects.create(
        first_name=user.first_name,
        email=user.email,
        price=total_price,
        payment_id=payment_id
    )

    # ✅ Update orders as complete instead of deleting
    # orders.update(complete=True, transaction_id=payment_id)

    return render(request, "payment_success.html", {"payment_id": payment_id})







def checkout_order(request):
    if request.method == 'POST':
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        pincode = request.POST.get('pincode')
        cart = Cart(request.session)
        for item in cart.items:
            Order.objects.create(
                image=item.product.image,
                product=item.product.name,
                user=request.user,
                quantity=item.quantity,
                price=item.price,
                total=item.subtotal,
                address=address,
                phone=phone,
                pincode=pincode,
            )
        cart.clear()
        return redirect('order')

    return render(request, 'checkout_form.html')

@login_required
def track_order_view(request):
    orders = Order.objects.filter(user=request.user).order_by('-date')
    print("Orders for user:", orders)  # DEBUG
    context = {'orders': orders}
    return render(request, 'track_order.html', context)



def download_invoice(request, order_id):
    # generate/download logic here
    return HttpResponse("Invoice logic goes here")
