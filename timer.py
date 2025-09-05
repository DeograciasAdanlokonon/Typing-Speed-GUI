import time
import threading


class CountUpTimer:
    def __init__(self):
        self._start_time = None
        self._elapsed_time = 0
        self._running = False
        self._thread = None
        self._callback = None  # function to call on update

    def start(self, callback=None):
        """Start the timer. Optionally pass a callback to update the view."""
        if not self._running:
            self._start_time = time.time() - self._elapsed_time
            self._running = True
            self._callback = callback
            self._thread = threading.Thread(target=self._update)
            self._thread.daemon = True
            self._thread.start()

    def _update(self):
        """Private: runs in background to update time."""
        while self._running:
            self._elapsed_time = time.time() - self._start_time
            if self._callback:
                self._callback(self.format_time())
            time.sleep(1)

    def stop(self):
        """Pause the timer."""
        self._running = False

    def reset(self):
        """Reset the timer to 0."""
        self._elapsed_time = 0
        self._start_time = time.time()

    def get_time(self):
        """Get the elapsed time in seconds."""
        return self._elapsed_time

    def format_time(self):
        """Return formatted mm:ss string."""
        minutes, seconds = divmod(int(self._elapsed_time), 60)
        return f"{minutes:02d}:{seconds:02d}"