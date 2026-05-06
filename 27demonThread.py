import threading
import time

def backgroundTask():
    while True:
        print("Background task running...")
        time.sleep(1)

# Create a daemon thread
t1 = threading.Thread(target=backgroundTask)
t1.daemon = True
t1.start()
time.sleep(3)
print("Main program ends.")        