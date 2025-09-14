from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_data, name ='login'),
    path('login/', views.login_data, name ='login'),
    path('register/', views.register_data, name='register'),
    path('logout/', views.logout, name='logout'),

    path('dash/', views.dashboard_data, name='dash'),
    path('home/', views.home_data, name='home'),
    path('mobile/', views.mobile_data, name='mobile'),
    path('laptop/', views.laptop_data, name='laptop'),
    path('smartwatch/', views.smartwatch_data, name='smartwatch'),
    path('kitchen/', views.kitchen_data, name='kitchen'),
    path('electronics/', views.electronics_data, name='electronics'),
    path('bags/', views.bags_data, name='bags'),
    path('toys/', views.toys_data, name='toys'),
    path("sports/",views.sports_data,name="sports"),

    path('Addcart/', views.add_cart, name='add_cart'),
    path('cart/', views.cart_data, name='cart'),
    path('cart/removecart/<int:id>/',views.Remove_cart,name='remove'),
    path('about/', views.about_data, name='about'),
    path('contact/', views.contact_data, name='contact'),
    path('help/', views.help_data, name='help'),
    path('profile/', views.profile_data, name='profile'),
    path('profileupdate/', views.profile_update, name='profileupdate'),
    path('buy/', views.buy_now, name='buy'),
    path('confirmation/', views.confirmation_data, name='confirmation'),
    path('success/<int:order_id>/', views.success_data, name='success'),
    path('feedback/', views.feedback_data, name='feedback')
]