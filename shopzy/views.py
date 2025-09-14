from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Regform,Product,Feedbackpage,Orderdata
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password, check_password



def register_data(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone = request.POST.get('phone')
        if password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')
        if Regform.objects.filter(email=email).exists():
            messages.error(request, 'Email is already registered!')
            return redirect('register')
        if Regform.objects.filter(name=username).exists():
            messages.error(request, 'Username is already taken!')
            return redirect('register')
        if not username or not email :
            messages.error(request, 'Username and Email are required!')
            return redirect('register')
        if not phone.isdigit() or len(phone) != 10:
            messages.error(request, 'Phone number must be 10 digits!')
            return redirect('register')
        Regform.objects.create(
            name=username,
            email=email,
            phone=phone,
            password=password  
        )
        messages.success(request, 'Registration successful! Please login.')
        return redirect('login')
    return render(request,'register.html')

def login_data(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')  

        user = Regform.objects.filter(name=username, password=password).first()  
        if user:
            request.session['username'] = username
            request.session['user_id'] = user.id  
            return redirect('dash')
        else:
            messages.error(request, 'Invalid username or password!')

    return render(request, 'login.html')

def profile_data(request):
    if 'username' not in request.session:
        return redirect('login')
    
    user_id = request.session.get('user_id')
    user = Regform.objects.get(id=user_id)
    
    if request.method == 'POST':
        user.name = request.POST.get('username', user.name)
        user.email = request.POST.get('email', user.email)
        user.phone = request.POST.get('phone', user.phone)
        user.save()
        messages.success(request, 'Profile updated successfully!')
    
    return render(request, 'profile.html', {'user': user})
def profile_update(request):
    if 'user_id' not in request.session:
        return redirect('login')

    user_id = request.session.get('user_id')
    user = Regform.objects.get(id=user_id)

    if request.method == 'POST':
        new_email = request.POST.get('email')
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if new_email and new_email != user.email:
            user.email = new_email

        if old_password and new_password and confirm_password:
            if not check_password(old_password, user.password):
                messages.error(request, " Old password incorrect")
                return redirect('update_profile')

            if new_password != confirm_password:
                messages.error(request, " New password & confirm password not matching")
                return redirect('update_profile')

            user.password = make_password(new_password)

        user.save()
        messages.success(request, "Profile updated successfully")
        return redirect('update_profile')

    return render(request, 'update_profile.html', {'user': user})

    

def logout(request):
    request.session.flush()
    return redirect('login')
def add_cart(request):
    if request.method == "POST":
        category= request.POST.get("category")
        name= request.POST.get("name")
        price= request.POST.get("price")
        image= request.POST.get("image")
    

        material_data={
            "category":category,
            "name":name,
            "price":price,
            "image":image,
        
            }
        if material_data:
            Product.objects.create(**material_data)
            return redirect('/cart/')
    category=request.POST.get('category','mobile')
    all_category=['mobile','laptop','smartwatch','kitchen','electronics','bags']
    if category not in all_category:
        category='mobile'
    return render(request,f'{category}.html')
def cart_data(request):
    cart_products=Product.objects.all()
    return render(request,'cart.html',{'cart_items':cart_products})
def Remove_cart(request,id:int):
    if request.method == 'POST':
        item=Product.objects.get(id=id)
        item.delete()
        messages.success(request, "Item removed for cart")
    return redirect('/cart/')

def buy_now(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        price = float(request.POST.get('price', 0))
        image = request.POST.get('image')
        quantity = int(request.POST.get('quantity', 1))
        if quantity<1:
            quantity=1
        if quantity>5:
            quantity=5
        total = price * quantity
        gst_amount = total * 0.18
        discount = 0.10
        discount_amount = total * discount
        final_total = total + gst_amount - discount_amount

        buy_data = {
            "name": name,
            "category": category,
            "price": price,
            "image": image,
            "quantity": quantity,
            "total": total,
            "gst_amount": gst_amount,
            "discount_amount": discount_amount,
            "final_total": final_total,
        }
        return render(request, 'confirmation.html', {'ordata': buy_data})

def confirmation_data(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        name = request.POST.get('name')
        category = request.POST.get('category')
        price = float(request.POST.get('price', 0))
        quantity = int(request.POST.get('quantity', 1))
        image = request.POST.get('image')
        total = price * quantity
        gst_amount = total * 0.18
        discount_amount = total * 0.10
        final_total = total + gst_amount - discount_amount
        payment_method = request.POST.get('payment')



        order = Orderdata.objects.create(
            fullname=fullname,
            email=email,
            phone=phone,
            address=address,
            name=name,
            category=category,
            image=image,
            price=price,
            quantity=quantity,
            total=total,
            gst_amount=gst_amount,
            discount_amount=discount_amount,
            final_total=final_total,
            payment_method=payment_method
            
        )
        order.save()
        return redirect('success', order_id=order.id) 

    return render(request, 'confirmation.html')

def success_data(request, order_id):
    order = Orderdata.objects.get(id=order_id)
    return render(request, "success.html", {'order': order})


def feedback_data(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        rating=request.POST.get('rating')
        feedback=request.POST.get('feedback')

        Feedbackpage.objects.create(
            name=name,
            email=email,
            rating=rating,
            feedback=feedback
        )
        messages.success(request, 'Thank you for your feedback!')
        return redirect('/home/')
    return render(request, "feedback.html")

def home_data(request):
    return render(request,"home.html")

def dashboard_data(request):
    return render(request,"dashboard.html")
def mobile_data(request):
    return render(request,"mobile.html")
def laptop_data(request):
    return render(request,"laptop.html")
def smartwatch_data(request):
    return render(request,"smartwatch.html")
def toys_data(request):
    return render(request,"toys.html")
def sports_data(request):
    return render(request,"sports.html")

def kitchen_data(request):
    return render(request,"kitchen.html")
def electronics_data(request):
    return render(request,"electronics.html")
def bags_data(request):
    return render(request,"bags.html")
def about_data(request):
    return render(request,"about.html")
def contact_data(request):
    return render(request,"contact.html")
def help_data(request):
    return render(request,"help.html")













