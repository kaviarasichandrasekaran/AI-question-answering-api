import time

start_time = time.perf_counter()

time.sleep(2)

end_time = time.perf_counter()

execution_time = end_time - start_time

print(f"Execution time: {execution_time:.2f} seconds")