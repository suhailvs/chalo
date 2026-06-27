import json
from datetime import datetime, timezone, timedelta
from django.db import transaction
from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
from django.template.loader import render_to_string
from django.db.models import Prefetch
from .models import Route, Stop, RouteStop, Trip, StopGroup
from .utils import route_details, route_live, search_stops, remove_duplicates


def get_or_create_stop(stop_data):
    group, _ = StopGroup.objects.get_or_create(name=stop_data.get("stop_name"))
    stop, _created = Stop.objects.update_or_create(
        stop_id=stop_data["stop_id"],
        defaults={
            "short_id": stop_data.get("short_id"),
            "group": group,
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
    from_stop = request.GET.get("from_stop",None)
    to_stop = request.GET.get("to_stop",None)
    if from_stop and to_stop:
        from_stops = RouteStop.objects.filter(stop__group_id=from_stop).select_related("route")
        routes = []
        for from_rs in from_stops:
            try: to_rs = RouteStop.objects.get(route=from_rs.route,stop__group_id=to_stop)
            except RouteStop.DoesNotExist: continue
            if from_rs.order < to_rs.order:
                routes.append(from_rs.route)
    else:            
        routes = Route.objects.select_related("first_stop", "last_stop").order_by("route_name")
    return render(request, "myapp/route_list.html", {"routes": routes})

def route_map(request,pk):
    route = Route.objects.get(id=pk)
    stops = route.routestop_set.select_related("stop").order_by("order")
    stops_json = [
        {'lat': s.stop.stop_lat, 'lng': s.stop.stop_lon, 'name': s.stop.display_name}
        for s in stops
    ]
    return render(request, 'myapp/map.html', {'polyline': route.polyline,'stops': stops_json})

def route_detail(request, pk):
    route = Route.objects.get(id=pk)
    stops = route.routestop_set.select_related("stop").order_by("order")
    trips = route.trip_set.order_by("start_time")
    return render(request, "myapp/route_detail.html", {"route": route,"route_stops": stops, "trips": trips})

def route_detail2(request, pk):
    route = Route.objects.get(id=pk)
    stops = route.routestop_set.select_related("stop").order_by("order")
    return render(request, "myapp/route_detail2.html", {"route": route,"route_stops": stops})

def route_live_status(request, pk):
    route = Route.objects.get(id=pk)
    route_stops = RouteStop.objects.filter(route=route).select_related("stop")
    raw_data = remove_duplicates(route_live(route.route_id,route.first_stop.stop_id)['routeLiveInfo'])
    current_time = int(datetime.now().timestamp() * 1000)    
    ms_to_time = lambda ms: datetime.fromtimestamp(ms / 1000, tz=timezone(timedelta(hours=5, minutes=30))).strftime('%H:%M:%S')
    
    buses_by_stop = {}
    for bus in raw_data.values():
        if current_time - bus["tS"] > 15 * 60 * 1000:continue
        buses_by_stop.setdefault(bus['psId'], []).append({
            "vNo": bus["vNo"],
            "psTime_fmt": ms_to_time(bus["psTime"]),
            "tS_fmt": ms_to_time(bus["tS"]),
            "eta_min": bus["eta"] // 60,
            "eta_sec": bus["eta"] % 60,
            "psId": bus["psId"],
            "psName":"PS Name",
        })
        # v = {k.lstrip('_'): val for k, val in bus.items()}
        # rs = RouteStop.objects.filter(route__route_id=route_id,stop__stop_id=v['psId']).first()
        # v['psName'] = rs.stop.display_name if rs else '-'
        # v['order'] = rs.order if rs else 9999

    stops_data = []
    for rs in route_stops:
        stop = rs.stop
        stops_data.append({
            "name": stop.group.name,
            "platform": "Platform 1",
            "buses": buses_by_stop.get(stop.stop_id, []),
        })
    import time
    time.sleep(2)
    return JsonResponse({"route_id": route.route_id, "stops": stops_data})

def stop_tracking(request):
    stop_id = request.GET['stop']
    route_id = request.GET['route']
    raw_data = remove_duplicates(route_live(route_id,stop_id)['routeLiveInfo'])
    current_time = int(datetime.now().timestamp() * 1000)    
    ms_to_time = lambda ms: datetime.fromtimestamp(ms / 1000, tz=timezone(timedelta(hours=5, minutes=30))).strftime('%H:%M:%S')
    vehicles = []
    for bus in raw_data.values():
        if current_time - bus["tS"] > 15 * 60 * 1000:continue
        v = {k.lstrip('_'): val for k, val in bus.items()}
        v['psTime_fmt'] = ms_to_time(v['psTime'])
        v['tS_fmt'] = ms_to_time(v['tS'])
        v['eta_min'] = v['eta'] // 60
        v['eta_sec'] = v['eta'] % 60
        rs = RouteStop.objects.filter(route__route_id=route_id,stop__stop_id=v['psId']).first()
        v['psName'] = rs.stop.display_name if rs else '-'
        v['order'] = rs.order if rs else 9999
        vehicles.append(v)
    vehicles.sort(key=lambda v: v['order'])
    html = render_to_string('myapp/tracking_partial.html', {'vehicles': vehicles, 'stop_id': stop_id})
    return HttpResponse(html)

def stop_search(request):
    term = request.GET.get("term", "")
    matched_ids = [pid for _, score, pid in search_stops(term)]
    stopgroups = StopGroup.objects.filter(id__in=matched_ids)
    results=[{"id": sg.id,"text": sg.name} for sg in stopgroups]
    return JsonResponse({"results": results})

@transaction.atomic
def import_route(request):
    route_id = request.GET['route']
    if Route.objects.filter(route_id=route_id):
        return JsonResponse({"error": f"route({route_id}) already exists in DB."}, status=400)
    payload = route_details(route_id,datetime.today().strftime("%A").lower())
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