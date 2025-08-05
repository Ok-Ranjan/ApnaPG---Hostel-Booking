from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.homepage, name="home"),
    path('room/<int:room_id>/', views.room_detail, name="room_detail"),
    path('booking/<int:booking_id>/confirmation/', views.booking_confirmation, name="booking_confirmation"),

    # Auth
    path('signup/', views.signup, name="signup"),
    path('login/', auth_views.LoginView.as_view(), name="login"),
    path('logout/', views.custom_logout, name="logout"),
    path('my-bookings/', views.my_bookings, name="my_bookings"),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('mess-menu/', views.weekly_mess_menu, name='weekly_menu'),
    # path('search/', views.search_rooms, name='search_rooms'),
    path('contact/', views.contact_page, name='contact'),
    path('facilities/', views.facilities_page, name='facilities'),
    path('profile/', views.profile_page, name='profile'),

]
