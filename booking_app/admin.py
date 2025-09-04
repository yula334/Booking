from django.contrib import admin
from .models import Room, Catagory, Booking 
# Register your models here.
admin.site.register(Catagory)
admin.site.register(Room)
admin.site.register(Booking)