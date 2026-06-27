import requests
import json
def route_live(route,stop):
    url = f'https://chalo.com/app/api/vasudha/track/route-live-info/palakkad/{route}?stopIds={stop}'
    headers = {
        'sec-ch-ua-platform': '"Linux"',
        'Referer': f'https://chalo.com/app/live-tracking/route-map/{route}',
        'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'x-type': 'pass',
        'source': '1',
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
        'Accept': 'application/json',
    }    
    response = requests.get(url, headers=headers)
    data = response.json()
    # data = {'routeLiveInfo': {'00RgbhC7pLXk8': '{"lSId":"pUEvXzth","_longitude":76.6495,"eta":274,"vNo":"RSC981","bearing":75,"opId":"275","psId":"rvErHuZY","_isHalted":true,"_latitude":10.767645,"psTime":1780918932234,"tS":1780919686234,"sId":"ZnNacAfy"}', '00RdMHB3nXxrd': '{"lSId":"pUEvXzth","_longitude":76.21053,"eta":32,"vNo":"RNK366","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":false,"_latitude":10.517712,"psTime":1780882629068,"tS":1780883080077,"sId":"pUEvXzth"}', '00RdmIkcupHn8': '{"lSId":"pUEvXzth","_longitude":76.210526,"eta":38,"vNo":"RSC981","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.517965,"psTime":1780888100352,"tS":1780890913353,"sId":"pUEvXzth"}', '00ReZmcinxYP3': '{"lSId":"pUEvXzth","_longitude":76.210175,"eta":0,"vNo":"RNK366","bearing":1,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.517794,"psTime":1780898991004,"tS":1780900274996,"sId":"pUEvXzth"}', '00RgrWC4ayacw': '{"lSId":"pUEvXzth","_longitude":76.210464,"eta":31,"vNo":"RNC217","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.517968,"psTime":1780927652911,"tS":1780928757965,"sId":"pUEvXzth"}', '00RddrYIoB7HD': '{"lSId":"pUEvXzth","_longitude":76.21079,"eta":44,"vNo":"RSK237","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.517736,"psTime":1780886418746,"tS":1780887054741,"sId":"pUEvXzth"}', '00TjV6EQr1q3X': '{"lSId":"pUEvXzth","_longitude":76.319176,"eta":140,"vNo":"RSC282","bearing":240,"opId":"275","psId":"bpbYOptr","_isHalted":false,"_latitude":10.555163,"psTime":1782522169000,"tS":1782522269000,"sId":"xDXdYaje"}', '00TjcVGv1EKiz': '{"lSId":"pUEvXzth","_longitude":76.50444,"eta":265,"vNo":"RAM216","bearing":238,"opId":"275","psId":"BFBjnuSa","_isHalted":false,"_latitude":10.616202,"psTime":1782522152976,"tS":1782522266984,"sId":"sMXbSLKF"}', '00RexDmGZogfS': '{"lSId":"pUEvXzth","_longitude":76.64946,"eta":416,"vNo":"RSC981","bearing":75,"opId":"275","psId":"rvErHuZY","_isHalted":true,"_latitude":10.767635,"psTime":0,"tS":1780898740308,"sId":"ZnNacAfy"}', '00RezNjY7SdXh': '{"lSId":"pUEvXzth","_longitude":76.21001,"eta":0,"vNo":"RRA890","bearing":1,"opId":"275","psId":"rOvVlRSW","_isHalted":false,"_latitude":10.517722,"psTime":1780900901700,"tS":1780902064183,"sId":"pUEvXzth"}', '00Rhjk8R8CY2K': '{"lSId":"pUEvXzth","_longitude":76.649155,"eta":301,"vNo":"RSC981","bearing":64,"opId":"275","psId":"rvErHuZY","_isHalted":false,"_latitude":10.767301,"psTime":0,"tS":1780933813158,"sId":"ZnNacAfy"}', '00Re7ILFVaeCU': '{"lSId":"pUEvXzth","_longitude":76.210686,"eta":43,"vNo":"RSC852","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.517736,"psTime":1780891934792,"tS":1780892572795,"sId":"pUEvXzth"}', '00Tjb6g53daWC': '{"lSId":"pUEvXzth","_longitude":76.44585,"eta":139,"vNo":"RNK366","bearing":244,"opId":"275","psId":"xxKwFkKC","_isHalted":false,"_latitude":10.587664,"psTime":1782521973202,"tS":1782522260189,"sId":"rxvrfgTR"}', '00TjhCEKXcSiz': '{"lSId":"pUEvXzth","_longitude":76.59327,"eta":190,"vNo":"RNC630","bearing":199,"opId":"275","psId":"oMjrxmzh","_isHalted":false,"_latitude":10.704097,"psTime":1782522187995,"tS":1782522264332,"sId":"KQnDEOXC"}', '00ReipzXZOBN5': '{"lSId":"pUEvXzth","_longitude":76.210686,"eta":31,"vNo":"RSE560","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.517716,"psTime":1780898548707,"tS":1780899147662,"sId":"pUEvXzth"}', '00Rf069J8Hk5F': '{"lSId":"pUEvXzth","_longitude":76.21045,"eta":34,"vNo":"RSK237","bearing":268,"opId":"275","psId":"rOvVlRSW","_isHalted":true,"_latitude":10.51807,"psTime":1780903580672,"tS":1780904709734,"sId":"pUEvXzth"}', '00TjMoKG6CViF': '{"lSId":"pUEvXzth","_longitude":76.21533,"eta":96,"vNo":"RSE560","bearing":71,"opId":"275","psId":"pBiZNSPH","_isHalted":false,"_latitude":10.52241,"psTime":1782522106479,"tS":1782522267474,"sId":"nvEAADNa"}'}, 'stopsEta': {'rvErHuZY': {'00RgbhC7pLXk8': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSC981","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780919629229}', '00RdMHB3nXxrd': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RNK366","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780883080077}', '00RdmIkcupHn8': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSC981","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780890830341}', '00ReZmcinxYP3': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RNK366","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780900227996}', '00RgrWC4ayacw': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RNC217","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780928652910}', '00RddrYIoB7HD': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSK237","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780886968743}', '00TjV6EQr1q3X': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSC282","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1782522269000}', '00TjcVGv1EKiz': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RAM216","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1782522266984}', '00RexDmGZogfS': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSC981","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780898693308}', '00RezNjY7SdXh': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RRA890","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780902064183}', '00Rhjk8R8CY2K': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSC981","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780933766164}', '00Re7ILFVaeCU': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSC852","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780892554788}', '00Tjb6g53daWC': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RNK366","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1782522260189}', '00TjhCEKXcSiz': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RNC630","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1782522208018}', '00ReipzXZOBN5': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSE560","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780899070659}', '00Rf069J8Hk5F': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSK237","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1780904641747}', '00TjMoKG6CViF': '{"lSId":"pUEvXzth","eta":-1,"isHalted":false,"vNo":"RSE560","ag":"ksrtc","dist":0,"dest":"Thrissur Bus Stand","rN":"Palakkad-Thrissur","tS":1782522247482}'}}}
    return data
    
def remove_duplicates(data):
    # remove_duplicate_bus_no_with_latest_ts
    latest = {}
    for key, raw_value in data.items():
        if not raw_value:
            continue
        entry = json.loads(raw_value)
        v_no = entry.get("vNo")
        ts = entry.get("tS", 0)
        if v_no not in latest or ts > latest[v_no][1].get("tS", 0):
            latest[v_no] = (key, entry)
    return {key: entry for key, (key, entry) in latest.items()}

def route_details(route,day):
    '''
    Get full route details. all stops for a route.
    '''
    url = 'https://chalo.com/app/api/scheduler_v4/v4/palakkad/routedetailslive'
    headers = {
        'accept': 'application/json',
        'accept-language': 'en-US,en;q=0.9',
        'priority': 'u=1, i',
        'referer': f'https://chalo.com/app/live-tracking/route-map/{route}',
        'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Linux"',
        'sec-fetch-dest': 'empty',
        'sec-fetch-mode': 'cors',
        'sec-fetch-site': 'same-origin',
        'source': '1',
        'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
        'x-type': 'pass',
    }
    cookies = {
        '_gcl_au': '1.1.1984223656.1782373503',
        '_fbp': 'fb.1.1782373503545.596836865874114001',
        '_ga': 'GA1.1.1496000061.1782373504',
        '_ga_5PRF9T2GLN': 'GS2.1.s1782373504$o1$g0$t1782373506$j58$l0$h0',
        '_ga_SEWPQ4G3XZ': 'GS2.1.s1782373509$o1$g1$t1782376462$j46$l0$h0',
        'mp_b1925cf6c0b3db7d5f3904a66abf8ec7_mixpanel': '{"distinct_id":"fb3bd81658762d8ea2b2a083d861d659","$device_id":"69b9c059-6e28-4b09-a3e8-f941e2c18f3f","$initial_referrer":"https://chalo.com/chalo-app/track-your-bus-live","$initial_referring_domain":"chalo.com","__mps":{},"__mpso":{},"__mpus":{},"__mpa":{},"__mpu":{},"__mpr":[],"__mpap":[],"$user_id":"fb3bd81658762d8ea2b2a083d861d659","clientSource":"PWA","appVersionCode":"1001","selected language":"English","timeZone":"+05:30","deviceId":"fb3bd81658762d8ea2b2a083d861d659","mailId":"","phone":"7356775981","gender":"","firstName":"","lastName":"","mobileNumber":"7356775981","userId":"7356775981","selectedCity":"palakkad"}',
    }
    params = {'route_id': route,'day': day}
    response = requests.get(url, headers=headers, cookies=cookies, params=params)
    print(response.status_code,day)
    print(response.json())    
    return response.json()



from django.core.cache import cache
from rapidfuzz import process, fuzz

def get_stopgroup_choices():
    from .models import StopGroup
    choices = cache.get("stopgroup_choices")
    if choices is None:
        choices = {stopgroup.id: stopgroup.name for stopgroup in StopGroup.objects.all()}
        cache.set("stopgroup_choices", choices, timeout=None)
    return choices

def search_stops(query, limit=10):
    choices = get_stopgroup_choices()
    return process.extract(query, choices, scorer=fuzz.WRatio, limit=limit)