"""Score a single locked prediction against a revealed reference (stdlib only)."""
import argparse
import json
import math
from datetime import datetime

EARTH_RADIUS_M = 6371008.8

def haversine(lat1, lon1, lat2, lon2):
    if any(not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v)
           for v in (lat1, lon1, lat2, lon2)):
        raise ValueError("Coordinates must be finite numbers")
    if not (-90 <= lat1 <= 90 and -90 <= lat2 <= 90 and
            -180 <= lon1 <= 180 and -180 <= lon2 <= 180):
        raise ValueError("Coordinates out of range")
    a, b = map(math.radians, (lat1, lat2))
    dp, dl = math.radians(lat2-lat1), math.radians(lon2-lon1)
    h = math.sin(dp/2)**2 + math.cos(a)*math.cos(b)*math.sin(dl/2)**2
    return 2*EARTH_RADIUS_M*math.asin(math.sqrt(max(0, min(1, h))))

def parse_timestamp(value):
    if value is None:
        return None
    dt = datetime.fromisoformat(value)
    if dt.utcoffset() is None:
        raise ValueError("Timestamp must include a time zone offset")
    return dt

def seconds_of_day(dt):
    return dt.hour*3600+dt.minute*60+dt.second+dt.microsecond/1e6

def thresholds(value, bands):
    return {str(b): None if value is None else value <= b for b in bands}

def score(case):
    p, r = case["prediction"], case["reference"]
    coords = [p.get("latitude"), p.get("longitude"), r.get("latitude"), r.get("longitude")]
    distance = None if None in coords else haversine(*coords)
    pt, rt = parse_timestamp(p.get("timestamp")), parse_timestamp(r.get("timestamp"))
    date_days = clock_secs = instant_secs = signed_secs = None
    if pt is not None and rt is not None:
        date_days = abs((pt.date()-rt.date()).days)
        diff = abs(seconds_of_day(pt)-seconds_of_day(rt))
        clock_secs = min(diff, 86400-diff)
        signed_secs = (pt-rt).total_seconds()
        instant_secs = abs(signed_secs)
    pf, rf = p.get("focal_length_mm"), r.get("focal_length_mm")
    focal_error = None if pf is None or rf is None else abs(pf-rf)
    def covered(value, radius):
        return None if value is None or radius is None else value <= radius
    return {
        "case_id": case.get("case_id"),
        "location_error_m": distance,
        "coordinate_precision": r.get("coordinate_precision", "unknown"),
        "date_error_days": date_days,
        "clock_error_s": clock_secs,
        "instant_error_s": instant_secs,
        "signed_instant_error_s": signed_secs,
        "focal_length_error_mm": focal_error,
        "place_matches": {k: None if p.get(k) is None or r.get(k) is None else
                          p[k].strip().casefold() == r[k].strip().casefold()
                          for k in ("country", "region", "city", "landmark")},
        "thresholds": {
            "distance_m": thresholds(distance, (10, 100, 1000, 10000)),
            "date_days": thresholds(date_days, (0, 1, 7)),
            "instant_s": thresholds(instant_secs, (1, 60, 300, 3600))
        },
        "interval_coverage": {
            "location": covered(distance, p.get("location_radius_m")),
            "clock": covered(clock_secs, p.get("clock_radius_s"))
        }
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="Path to a case JSON")
    args = parser.parse_args()
    with open(args.case, encoding="utf-8") as f:
        print(json.dumps(score(json.load(f)), indent=2, ensure_ascii=False))
