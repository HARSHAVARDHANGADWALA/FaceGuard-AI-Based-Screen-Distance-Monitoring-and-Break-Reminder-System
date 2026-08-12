import time


class ScreenTimer:

    def __init__(self):
        self.start_time = None
        self.total_time = 0
        self.running = False

    def start(self):
        if not self.running:
            self.start_time = time.time()
            self.running = True

    def stop(self):
        if self.running:
            self.total_time += time.time() - self.start_time
            self.running = False

    def get_time(self):
        if self.running:
            return self.total_time + (time.time() - self.start_time)
        return self.total_time

    def get_formatted_time(self):
        seconds = int(self.get_time())

        hrs = seconds // 3600
        mins = (seconds % 3600) // 60
        secs = seconds % 60

        return f"{hrs:02}:{mins:02}:{secs:02}"

    def reset(self):
        self.start_time = None
        self.total_time = 0
        self.running = False