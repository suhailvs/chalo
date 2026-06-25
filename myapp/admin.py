from django.contrib import admin
from .models import Stop, User,Route,RouteStop


admin.site.register(User)
admin.site.register(Stop)
admin.site.register(Route)
admin.site.register(RouteStop)