from django.shortcuts import render,redirect
from .models import Product

def home(request):
    return render(request,'home.html',)

def register(request):
    return render(request,'register.html')
def login(request): 
    if request.method == 'POST':
        return redirect('about')
    return render(request,'login.html')

def laptop(request):
    products=Product.objects.all()
    return render(request,'laptop.html',  {'products':products} )
def abaya(request):
    products=Product.objects.all()
    return render(request,'abayas.html', {'products':products})
def dress(request):
    products=Product.objects.all()
    return render(request,'dress.html', {'products':products})
def about(request):
    return render(request , 'about.html')
def contact(request):
    return render(request , 'contact.html')
#add to cart
def add_to_cart(request):
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        cart = request.session.get('cart',[])
        cart.append(product_id)
        request.session['cart'] = cart
        print('cart saved:', cart)
        
    return redirect(request.META.get('HTTP_REFERER', '/'))
    #cart
def cart(request):
     products = []
     total = 0
         
     cart_ids = request.session.get('cart',[])
     print(cart_ids)
     
     for product_id in cart_ids:
        product=Product.objects.filter(id=product_id).first()
        
        if product:
            products.append(product)
            total+= product.price

     context = { 'products': products,'total':total}
            
     return render(request,'cart.html',context)

        #remove from cart
def remove_from_cart(request):
    if request.method == 'POST':
        product_id=request.POST.get('product_id')
        cart=request.session.get('cart',[])
        if product_id in cart:
            cart.remove(product_id)
            request.session['cart']=cart
            
    return redirect('cart')
#checkout
def checkout(request):
    products = []
    total = 0
   
    cart_ids = request.session.get('cart',[])
    print(cart_ids)
    
    for product_id in cart_ids:
        product=Product.objects.filter(id=product_id).first()
        if product:
            products.append(product)
            total+= product.price
    
    context = { 'products': products,'total':total}
                
    return render(request,'checkout.html',context)
    

    








