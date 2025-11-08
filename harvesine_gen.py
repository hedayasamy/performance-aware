import random
import json
import time
import threading
import math
from uuid import RESERVED_FUTURE


def generate_haversine_points(length: int):
    points = []
    for i in range(0, math.ceil(length / 4)):
        random_num = random.uniform(-180, 180)
        points.append(
            {"x0": random_num, "y0": random_num, "x1": random_num, "y1": random_num}
        )
        points.append(
            {"x0": random_num, "y0": random_num, "x1": random_num, "y1": random_num}
        )
        points.append(
            {"x0": random_num, "y0": random_num, "x1": random_num, "y1": random_num}
        )
        points.append(
            {"x0": random_num, "y0": random_num, "x1": random_num, "y1": random_num}
        )
    return points


def generate_haversine_points_main(total_length: int, threads_count: int):
    length = math.ceil(total_length / threads_count)
    threads = []

    for i in range(0, threads_count):
        thread = threading.Thread(target=generate_haversine_points, args=(length,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

        # Open the file in write mode ('w') and use json.dump() to write the data
        # try:
        #     with open(filename, "w") as f:
        #         json.dump(points, f)  # indent=4 for pretty-printing
        # except IOError as e:
        #     print(f"Error writing to file: {e}")


start_time = time.time()
generate_haversine_points_main(10000000, 100)

end_time = time.time()
print(end_time - start_time)
