from django.urls import path

from . import views

urlpatterns = [
    path("",views.route_list),
    path("route_map/<int:pk>/", views.route_map, name="route_map"),
    path("route_detail/<int:pk>/", views.route_detail, name="route_detail"),
    path("import-route/", views.import_route, name="import_route"),
    path('tracking/stop/', views.stop_tracking, name='stop_tracking'),
    path("stop-search/", views.stop_search, name="stop_search"),
]