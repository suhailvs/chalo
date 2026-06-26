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
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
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
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.route_name} ({self.route_id})"

class Trip(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    start_time = models.PositiveIntegerField()
    end_time = models.PositiveIntegerField()
    trip_duration = models.PositiveIntegerField()
    trip_id = models.CharField(max_length=20, unique=True)

    @staticmethod
    def format_seconds_as_time(seconds):
        hours, remainder = divmod(seconds, 3600)
        minutes, _seconds = divmod(remainder, 60)
        period = "AM" if hours < 12 else "PM"
        display_hour = hours % 12 or 12
        return f"{display_hour}:{minutes:02d} {period}"

    @staticmethod
    def format_seconds_as_duration(seconds):
        hours, remainder = divmod(seconds, 3600)
        minutes, _seconds = divmod(remainder, 60)
        if hours:
            return f"{hours} hr {minutes} min"
        return f"{minutes} min"

    @property
    def start_time_display(self):
        return self.format_seconds_as_time(self.start_time)

    @property
    def end_time_display(self):
        return self.format_seconds_as_time(self.end_time)

    @property
    def trip_duration_display(self):
        return self.format_seconds_as_duration(self.trip_duration)
    
class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    stop = models.ForeignKey(Stop, on_delete=models.CASCADE)
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.route.route_name} - {self.stop.stop_name}'
