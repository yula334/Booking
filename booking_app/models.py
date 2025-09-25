from django.db import models
from django.conf import settings

# Create your models here.
class Catagory(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class Room(models.Model):
    number = models.IntegerField()
    capacity = models.IntegerField()
    description = models.TextField()
    category = models.ForeignKey(Catagory, on_delete=models.CASCADE, related_name="rooms")
    price = models.FloatField()
    image = models.ImageField(upload_to="rooms", null=True)

    def __str__(self):
        return f"Room № {self.number} for {self.capacity}"
    
class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookings")
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    creation_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.room.number}"