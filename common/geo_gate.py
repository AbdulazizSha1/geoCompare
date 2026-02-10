import re

GEO_KEYWORDS = {
    "map", "mapping", "geomapping", "geospatial", "gis", "coordinate", "coordinates",
    "latitude", "lat", "longitude", "lon", "lng", "utm", "bbox", "bounding box",
    "geocode", "geocoding", "reverse geocoding", "routing", "route", "distance",
    "poi", "point of interest", "nearby", "near me", "radius",
    "openstreetmap", "osm", "overpass", "nominatim", "osrm", "tiles", "tile",
    "postgis", "spatial", "geometry", "geography", "st_intersects", "st_distance",
    "خريطة", "خرائط", "موقع", "مواقع", "إحداثيات", "خط العرض", "خط الطول",
    "تحديد موقع", "مسافة", "أقرب", "حول", "نقطة اهتمام", "تكويد جغرافي",
    "اوفر باس", "نوميناتيم", "اوبن ستريت ماب", "مسار", "توجيه"
}

LAT_LON_RE = re.compile(r"(-?\d{1,2}\.\d+)\s*,\s*(-?\d{1,3}\.\d+)")

def is_geomapping_query(q: str) -> bool:
    if not q or not q.strip():
        return False
    s = q.strip().lower()
    if LAT_LON_RE.search(s):
        return True
    return any(kw in s for kw in GEO_KEYWORDS)

def geo_only_or_refuse(q: str) -> str | None:
    if not is_geomapping_query(q):
        return (
            "Sorry!. I can only answer geomapping/geospatial questions.\n"
        )
    return None
