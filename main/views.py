from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Room, Booking, WeeklyMessMenu, Facility
import datetime
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .forms import ReviewForm, ContactForm
from django.db.models import Avg
# from django.db.models import Q

def homepage(request):
    # Auto update room availability based on past bookings
    today = datetime.date.today()
    past_bookings = Booking.objects.filter(checkout__lt=today, room__available=False)
    for booking in past_bookings:
        booking.room.available = True
        booking.room.save()

    rooms = Room.objects.filter(available=True)[:]

    # Get today's day name
    today = datetime.datetime.now().strftime("%A")
    
    # Fetch today's meals
    today_meals = WeeklyMessMenu.objects.filter(day=today)
    meals_dict = {}
    for meal in today_meals:
        meals_dict[meal.meal_type] = meal.items

    return render(request, 'main/home.html', {
        'rooms': rooms,
        'today': today,
        'today_meals': meals_dict
    })

def room_detail(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    reviews = room.reviews.all().order_by('-created_at')
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0

    # Check if POST is for booking
    if request.method == "POST" and "checkin" in request.POST:
        # Prevent booking if room is unavailable
        if not room.available:
            messages.error(request, "Sorry, this room is no longer available.")
            return redirect("room_detail", room_id=room.id)

        name = request.POST.get("name")
        email = request.POST.get("email")
        checkin = request.POST.get("checkin")
        checkout = request.POST.get("checkout")
        guests = request.POST.get("guests")

        booking = Booking.objects.create(
            user=request.user if request.user.is_authenticated else None,
            room=room,
            name=name,
            email=email,
            checkin=checkin,
            checkout=checkout,
            guests=guests
        )

        # Mark room as unavailable
        room.available = False
        room.save()

        return redirect("booking_confirmation", booking_id=booking.id)

    # Check if POST is for review
    elif request.method == "POST" and "rating" in request.POST:
        if request.user.is_authenticated:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.room = room
                review.user = request.user
                review.save()
                return redirect("room_detail", room_id=room.id)
        else:
            messages.error(request, "Please login to leave a review.")
            return redirect("login")
    else:
        form = ReviewForm()

    return render(request, 'main/room_detail.html', {
        'room': room,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
        'form': form
    })


def booking_confirmation(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)
    return render(request, "main/booking_confirmation.html", {"booking": booking})

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Auto login after signup
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'main/signup.html', {'form': form})

from django.contrib.auth.decorators import login_required

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, "main/my_bookings.html", {"bookings": bookings})

def custom_logout(request):
    logout(request)
    messages.success(request, "You have been successfully logged out.")
    return redirect('home')

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    booking.status = 'Cancelled'
    booking.room.available = True  # ✅ Make room available again
    booking.room.save()
    booking.save()
    messages.success(request, "Your booking has been cancelled successfully.")
    return redirect('my_bookings')

def weekly_mess_menu(request):
    menu = WeeklyMessMenu.objects.all().order_by('day', 'meal_type')
    
    # Group meals by day
    menu_by_day = {}
    for entry in menu:
        if entry.day not in menu_by_day:
            menu_by_day[entry.day] = {}
        menu_by_day[entry.day][entry.meal_type] = entry.items

    # Get today's day name
    today = datetime.datetime.now().strftime("%A")
    today_meals = menu_by_day.get(today, {})

    return render(request, 'main/weekly_menu.html', {
        'menu_by_day': menu_by_day,
        'today': today,
        'today_meals': today_meals
    })

# def search_rooms(request):
#     query = request.GET.get('q', '')
#     room_type = request.GET.get('room_type', '')
#     price_min = request.GET.get('price_min', '')
#     price_max = request.GET.get('price_max', '')

#     rooms = Room.objects.all()

#     if query:
#         rooms = rooms.filter(
#             Q(name__icontains=query) | Q(location__icontains=query)
#         )
#     if room_type:
#         rooms = rooms.filter(room_type=room_type)
#     if price_min:
#         rooms = rooms.filter(price__gte=price_min)
#     if price_max:
#         rooms = rooms.filter(price__lte=price_max)

#     return render(request, 'main/search_results.html', {
#         'rooms': rooms,
#         'query': query
#     })

def contact_page(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'main/contact.html', {'form': form})

def facilities_page(request):
    facilities = Facility.objects.all()
    return render(request, 'main/facilities.html', {'facilities': facilities})

@login_required
def profile_page(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booked_on')
    return render(request, 'main/profile.html', {'bookings': bookings})
