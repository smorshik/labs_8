import math
print("Input coordinates of two points.")
x1 = float(input("Starting latitude: "))
y1 = float(input("Ending longitude: "))
x2 = float(input("starting latitude: "))
y2 = float(input("Ending longitude: "))
R = 6371.01
def distance(lat1, lon1, lat2, lon2):
    ansver = R * math.acos(math.sin(lat1) * math.sin(lat2) + math.cos(lat1) * math.cos(lat2) * math.cos(lon1 - lon2))
    return ansver
print('the distance is', distance(math.radians(x1), math.radians(y1), math.radians(x2), math.radians(y2)), 'km')