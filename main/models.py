from django.db import models
from django.contrib.auth.models import User

class Room(models.Model):
    # ROOM_TYPES = [
    #     ('Single', 'Single'),
    #     ('Double', 'Double'),
    #     ('Triple', 'Triple'),
    #     ('AC', 'AC'),
    #     ('Non-AC', 'Non-AC'),
    # ]
    
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    # room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    image = models.ImageField(upload_to='room_images/')
    available = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)

    def __str__(self):
        return f"{self.name} - {self.location}"

class Booking(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    checkin = models.DateField()
    checkout = models.DateField()
    guests = models.PositiveIntegerField()
    booked_on = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.name} - {self.room.name} ({self.status})"

class WeeklyMessMenu(models.Model):
    DAYS_OF_WEEK = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]
    MEAL_TYPES = [
        ('Breakfast', 'Breakfast'),
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
    ]

    day = models.CharField(max_length=10, choices=DAYS_OF_WEEK)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    items = models.TextField()

    def __str__(self):
        return f"{self.day} - {self.meal_type}"

from django.contrib.auth.models import User

class Review(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(default=1)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.room.name} ({self.rating}★)"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"

class Facility(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=100, help_text="Font Awesome icon class (e.g. 'fa-solid fa-wifi')")
    description = models.TextField()

    def __str__(self):
        return self.name
