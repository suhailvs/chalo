from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_driver=models.BooleanField(default=False)

class Stop(models.Model):
    stop_id = models.CharField(max_length=20, unique=True)
    short_id = models.IntegerField()
    stop_name = models.CharField(max_length=255)
    stop_address = models.CharField(max_length=255, blank=True)
    stop_lat = models.FloatField()
    stop_lon = models.FloatField()
    city = models.CharField(max_length=100)
    transport_type = models.CharField(max_length=50)
    station_type = models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.stop_name} ({self.stop_id})"

class Route(models.Model):
    short_id = models.IntegerField(unique=True)
    route_id = models.CharField(max_length=20, unique=True)
    reverse_routeId = models.CharField(max_length=20, blank=True, null=True)
    route_name = models.CharField(max_length=255)
    internalName = models.CharField(max_length=50, blank=True, null=True)
    subCategory = models.CharField(max_length=30)
    serviceCategory = models.CharField(max_length=30)
    routeNamingScheme = models.CharField(max_length=20)
    direction = models.CharField(max_length=10)
    via = models.TextField(blank=True, help_text="Comma-separated list of intermediate stops")
    first_stop = models.ForeignKey(
        "Stop", related_name="routes_starting_here", on_delete=models.SET_NULL, null=True
    )
    last_stop = models.ForeignKey(
        "Stop", related_name="routes_ending_here", on_delete=models.SET_NULL, null=True
    )
    isPremiumBusRoute = models.BooleanField(default=False)
    polyline = models.TextField(blank=True, help_text="Encoded polyline string for the route path")
    
    def __str__(self):
        return f"{self.route_name} ({self.route_id})"

class Trip(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    start_time = models.PositiveIntegerField()
    end_time = models.PositiveIntegerField()
    trip_duration = models.PositiveIntegerField()
    trip_id = models.CharField(max_length=20, unique=True)
    
class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    stop = models.ForeignKey(Stop, on_delete=models.CASCADE)
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.route.route_name} - {self.stop.stop_name}'