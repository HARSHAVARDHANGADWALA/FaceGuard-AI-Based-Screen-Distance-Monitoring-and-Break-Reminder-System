from timer import ScreenTimer
import time

timer = ScreenTimer()

print("Starting timer...")
timer.start()

time.sleep(5)

timer.stop()

print(timer.get_formatted_time())