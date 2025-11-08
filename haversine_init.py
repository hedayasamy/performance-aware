from math import radians, sin, cos, sqrt, asin
import time
import json

json_file = open("data_10000000_flex.json")

start_time = time.time()
json_input = json.load(json_file)
mid_time = time.time()


def haversine_of_degrees(x0, y0, x1, y1, r):
    dy = radians(y1 - y0)
    dx = radians(x1 - x0)
    y0 = radians(y0)
    y1 = radians(y1)

    root_term = (sin(dy / 2) ** 2) + cos(y0) * cos(y1) * (sin(dx / 2) ** 2)
    result = 2 * r * asin(sqrt(root_term))

    return result


earth_radios_km = 6371
sum = 0
count = 0
for pair in json_input["pairs"]:
    sum += haversine_of_degrees(
        x0=pair["x0"], y0=pair["y0"], x1=pair["x1"], y1=pair["y1"], r=earth_radios_km
    )
    count += 1

average = sum / count
end_time = time.time()

print("Result: " + str(average))
print("Input = " + str(mid_time - start_time) + " seconds")
print("Math = " + str(end_time - mid_time) + " seconds")
print("Total = " + str(end_time - start_time) + " seconds")
print("Throughput = " + str(count / (end_time - start_time)) + " haversines/second")
