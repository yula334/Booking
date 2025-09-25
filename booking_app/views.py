from django.shortcuts import render
from booking_app.models import Room, Catagory, Booking
from django.contrib.auth.decorators import login_required

# Create your views here.
def main_page(request):
    rooms = Room.objects.all()
    context = {
        "rooms": rooms,
        "start_date": "",
        "end_date": "",
        "min_price": "",
        "max_price": "",
        "capacity": ""
    }
    if request.method == "POST":
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        capacity = request.POST.get("capacity")
        min_price = request.POST.get("min_price")
        max_price = request.POST.get("max_price")

        if start_date and end_date:
            if end_date < start_date:
                return render(request=request, template_name="booking_app/main_page.html", context=context)
            
            rooms = rooms.exclude(bookings__start_time__lt=end_date, bookings__end_time__gt=start_date)
        if capacity:
            rooms = rooms.filter(capacity__gte= int(capacity))
        if min_price:
            rooms = rooms.filter(price__gte= int(min_price))
        if max_price:
            rooms = rooms.filter(price__lte = int(max_price))

        context = {
            "rooms": rooms,
            "start_date": start_date,
            "end_date": end_date,
            "min_price": min_price,
            "max_price": max_price,
            "capacity": capacity
            }

    return render(request=request, template_name="booking_app/main_page.html", context=context)

def room_list(request):
    room = Room.objects.all()
    context = {
        "rooms": room
    }
    return render(request=request, template_name="booking_app/room_list.html", context=context)

def about(request):
    return render(request=request, template_name="booking_app/about.html")

@login_required(login_url="/login/")
def book_room(request):
    if request.method == "GET":
        room_id = request.GET.get("room_id")
        start_date = request.GET.get("start_date")
        end_date = request.GET.get("end_date")

        room = Room.objects.get(id = room_id)
        context = {
            "room": room,
            "start_date": start_date,
            "end_date": end_date
        }

        return render(request=request, template_name="booking_app/booking.html", context=context)
    elif request.method == "POST":
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        room_id = request.POST.get("room_id")

        room = Room.objects.get(id = room_id)
        context = {
            "room": room,
            "start_date": start_date,
            "end_date": end_date
        }

        if end_date < start_date:
            return render(request=request, template_name="booking_app/booking.html", context=context)
        
        if Booking.objects.filter(room=room, start_time__lt=end_date, end_time__gt=start_date).exists():
            return render(request=request, template_name="booking_app/booking.html", context=context)

        booking = Booking.objects.create(
            user = request.user,
            room = room,
            start_time = start_date,
            end_time = end_date
        )

        context = {
            "booking": booking
        }
        return render(request=request, template_name="booking_app/success.html", context=context)
    
@login_required(login_url="/login/")
def booking_history(request):
    bookings = Booking.objects.filter(user = request.user).order_by("-start_time")
    context = {
        "bookings": bookings
    }
    return render(request=request, template_name="booking_app/booking_history.html", context=context)