from django.contrib import admin
from .models import Room, Booking, WeeklyMessMenu, Review, ContactMessage

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "price_per_night", "available", "rating")
    list_filter = ("available", "location")
    search_fields = ("name", "location")

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("room", "name", "email", "checkin", "checkout", "guests", "status", "booked_on")
    list_filter = ("status", "checkin", "checkout")
    search_fields = ("name", "email", "room__name")
    list_editable = ("status",)  # Allows editing status directly in list view

@admin.register(WeeklyMessMenu)
class WeeklyMessMenuAdmin(admin.ModelAdmin):
    list_display = ('day', 'meal_type', 'items')
    list_filter = ('day', 'meal_type')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('room', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    ordering = ('-created_at',)

from .models import Facility

@admin.register(Facility)
class FacilityAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')
    search_fields = ('name',)
