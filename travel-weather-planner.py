distance_mi = 1000
is_raining = False
has_bike = True
has_car = False
has_ride_share_app = True

if not distance_mi:
    print(False)

if (distance_mi >= 1 and distance_mi <= 6) and is_raining == False and has_bike == False:
    print(False)