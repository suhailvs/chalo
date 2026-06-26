from django.db.models import Count
from myapp.models import Stop
# pip install geopy
from geopy.distance import geodesic

def print_km(stps):
    p1 = (stps[0].stop_lat, stps[0].stop_lon)
    distances = []
    for stp in stps[1:]:
        p2 = (stp.stop_lat, stp.stop_lon)
        dist=geodesic(p1, p2).km
        distances.append(dist)
    print(distances)
    
stops = Stop.objects.values("stop_name").annotate(
    total=Count("id")
).filter(total__gt=1)
for s in stops:
    stps = Stop.objects.filter(stop_name=s['stop_name'])
    stp_address = list(stps.values_list('stop_address',flat=True))
    if len(set(stp_address)) != 1:
        print([(stp.stop_name,stp.stop_address,stp.short_id) for stp in stps])
    else: print('equal')
    print_km(stps)