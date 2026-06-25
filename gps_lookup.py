import requests
import math
import time


def get_nearest_intersection(lat: float, lon: float) -> tuple:
    """
    Gets the latitude and longitude of the nearest street intersection via gps location.
    Returns in the form of (lon, lat).
    """
    url = "https://geocode.arcgis.com/arcgis/rest/services/World/GeocodeServer/reverseGeocode"
    params = {"location": f"{lon},{lat}", "featureTypes": "StreetInt", "f": "json"}
    response = requests.get(url, params=params)
    data = response.json()

    # return data
    return data["location"]["x"], data["location"]["y"]


def get_distance(lat: float, lon: float) -> float:
    """
    Get distance via pythagorean theorem.
    """
    int_lon, int_lat = get_nearest_intersection(lat, lon)
    lat_convert = 111111
    lon_convert = 111111 * math.cos(math.radians((int_lat + lat) / 2))
    x = (int_lon - lon) * lon_convert
    y = (int_lat - lat) * lat_convert

    return math.sqrt(x**2 + y**2)


def check_left_intersection(lat, lon, time):
    """
    Checks if the user has left the intersection.
    """
    if time.time() - time > 40:
        distance = get_distance(lat, lon)
        if distance > 20:
            return True



if __name__ == "__main__":
    lat, lon = (43.260039, -79.925413)

    data = get_nearest_intersection(lat, lon)
