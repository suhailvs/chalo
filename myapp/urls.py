from django.urls import path

from . import views

urlpatterns = [
    path("",views.home),
    path("<int:pk>/", views.route_map),
    path("import-route/", views.import_route, name="import_route"),
]