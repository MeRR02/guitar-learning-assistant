import winsound
import threading
import time

class Metronome:
    def __init__(self, bpm=60, beats_per_bar=4):
        self.bpm = bpm
        self.interval = 60 / bpm
        self.beats_per_bar = beats_per_bar
        self.is_running = False
        self.thread = None

    def _run(self):
        beat_count = 0
        next_beat_time = time.time()
        while self.is_running:
            # Play sound
            if beat_count % self.beats_per_bar == 0:
                winsound.Beep(1500, 40)  # strong beat
            else:
                winsound.Beep(1000, 30)  # weak beat

            beat_count += 1
            next_beat_time += self.interval

            remaining = next_beat_time - time.time()
            if remaining > 0:
                time.sleep(remaining)

    def start(self):
        if self.is_running:
            return  # already running
        self.is_running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def stop(self):
        self.is_running = False