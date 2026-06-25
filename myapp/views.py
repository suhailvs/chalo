from django.db import transaction
from django.shortcuts import render
from django.http import JsonResponse
from .models import Route, Stop, RouteStop, Trip
from .utils import route_details

def get_or_create_stop(stop_data):
    stop, _created = Stop.objects.update_or_create(
        stop_id=stop_data["stop_id"],
        defaults={
            "short_id": stop_data.get("short_id"),
            "stop_name": stop_data.get("stop_name", ""),
            "stop_address": stop_data.get("stop_address", ""),
            "stop_lat": stop_data.get("stop_lat"),
            "stop_lon": stop_data.get("stop_lon"),
            "city": stop_data.get("city", ""),
            "transport_type": stop_data.get("transport_type", ""),
            "station_type": stop_data.get("station_type", ""),
        },
    )
    return stop

def route_list(request):
    routes = Route.objects.select_related("first_stop", "last_stop").order_by("route_name")
    return render(request, "myapp/route_list.html", {"routes": routes})

def route_map(request,pk):
    route = Route.objects.get(id=pk)
    stops = route.routestop_set.select_related("stop").order_by("order")
    stops_json = [
        {'lat': s.stop.stop_lat, 'lng': s.stop.stop_lon, 'name': s.stop.stop_name}
        for s in stops
    ]
    return render(request, 'myapp/map.html', {'polyline': route.polyline,'stops': stops_json})

def route_detail(request, pk):
    route = Route.objects.get(id=pk)
    stops = route.routestop_set.select_related("stop").order_by("order")
    return render(request, "myapp/route_detail.html", {"route": route,"route_stops": stops})

@transaction.atomic
def import_route(request):
    route_id = request.GET['route']
    if Route.objects.filter(route_id=route_id):
        return JsonResponse({"error": f"route({route_id}) already exists in DB."}, status=400)
    payload = route_details(route_id,'thursday')
    route_data = payload.get("route")
    if not route_data:
        return JsonResponse({"error": "'route' key is required"}, status=400)
    first_stop_data = route_data.get("first_stop")
    last_stop_data = route_data.get("last_stop")
    first_stop = get_or_create_stop(first_stop_data) if first_stop_data else None
    last_stop = get_or_create_stop(last_stop_data) if last_stop_data else None
    route, _created = Route.objects.update_or_create(
        route_id=route_data["route_id"],
        defaults={
            "short_id": route_data.get("short_id"),
            "reverse_routeId": route_data.get("reverse_routeId") or None,
            "route_name": route_data.get("route_name", ""),
            "internalName": route_data.get("internalName") or None,
            "subCategory": route_data.get("subCategory", ""),
            "serviceCategory": route_data.get("serviceCategory", ""),
            "routeNamingScheme": route_data.get("routeNamingScheme", ""),
            "direction": route_data.get("direction", ""),
            "via": route_data.get("via", ""),
            "first_stop": first_stop,
            "last_stop": last_stop,
            "isPremiumBusRoute": route_data.get("isPremiumBusRoute", False),
            "polyline": route_data.get("polyline", ""),
        },
    )
    stop_sequence = route_data.get("stopSequenceWithDetails", [])
    RouteStop.objects.filter(route=route).delete()
    route_stops = []
    for index, stop_data in enumerate(stop_sequence):
        stop = get_or_create_stop(stop_data)
        route_stops.append(RouteStop(route=route, stop=stop, order=index))
    RouteStop.objects.bulk_create(route_stops)    
    trips_data = payload.get("trips", [])
    for trip_data in trips_data:
        Trip.objects.update_or_create(
            trip_id=trip_data["trip_id"],
            defaults={
                "route": route,
                "start_time": trip_data.get("start_time"),
                "end_time": trip_data.get("end_time"),
                "trip_duration": trip_data.get("trip_duration"),
            },
        )        
    return JsonResponse({"route_id": route.route_id,"stops": len(route_stops)},status=201)