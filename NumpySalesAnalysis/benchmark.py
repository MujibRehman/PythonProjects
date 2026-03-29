import numpy as np
import time

# Same dataset
sales_data = np.array([
    [1200, 1500, 1800],
    [1300, 1600, 1750],
    [1250, 1580, 1900],
    [1400, 1650, 2000],
    [1500, 1700, 2100],
    [1600, 1800, 2200]
])


def python_loop_sum(data):
    totals = [0, 0, 0]
    for row in data:
        for i in range(len(row)):
            totals[i] += row[i]
    return totals


def numpy_sum(data):
    return np.sum(data, axis=0)


start = time.time()
python_result = python_loop_sum(sales_data)
python_time = time.time() - start

start = time.time()
numpy_result = numpy_sum(sales_data)
numpy_time = time.time() - start

print("\n⏱ Performance Comparison")
print("Python Loop Result:", python_result)
print("NumPy Result:", numpy_result.tolist())
print(f"Python Time: {python_time:.8f}s")
print(f"NumPy Time: {numpy_time:.8f}s")
