import time
import threading

def numbers():
    print(f"Hello from {threading.current_thread().name}")
    for i in range(1, 6):
        print(f"Number is {i}")
        time.sleep(1)   

def alphabets():
    print(f"Hello from {threading.current_thread().name}")
    for i in ['a', 'b', 'c', 'd', 'e']:
        print(f"letter is {i}")    
        time.sleep(1)          

# Create threads
t1 = threading.Thread(target=numbers, name = "NumberThread")
t2 = threading.Thread(target=alphabets, name = "LetterThread")

#Start functions one after another
t1.start()
t2.start()

print(f"Is thread alive? {t1.is_alive()}")

# Wait for threads to complete
t1.join()
t2.join()

print("All tasks are completed!")
print(f"Is thread alive? {t1.is_alive()}")
