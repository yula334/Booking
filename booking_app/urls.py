from django.urls import path
from booking_app import views

urlpatterns = [
    path("", views.main_page, name="main_page"),
    path("rooms/", views.room_list, name="room_list"),
    path("about/", views.about, name="about"),
    path("booking/", views.book_room, name="booking"),
    path("my-booking/", views.booking_history, name="booking_history"),
]