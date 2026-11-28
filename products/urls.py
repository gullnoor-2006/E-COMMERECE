from django.urls import path
from. import views
urlpatterns = [
    path('',views.home,name='home'),
    path('register/',views.register,name='register'),
    path('login/',views.login,name='login'),
    path('laptop/',views.laptop,name='laptop'),
    path('abaya/',views.abaya,name='abaya'),
    path('dress/',views.dress,name='dress'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('cart/',views.cart,name='cart'),
    path('addcart/',views.add_to_cart,name='add_to_cart'),
    path('remove/',views.remove_from_cart,name='remove_from_cart'),
    path('checkout/',views.checkout,name='checkout'),
    ]