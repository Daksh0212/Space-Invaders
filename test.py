import time

start_time = time.time()


for _ in range(5):
    elapsed_time = time.time() - start_time
    print(elapsed_time)
    time.sleep(0.5)

# print(time.time())