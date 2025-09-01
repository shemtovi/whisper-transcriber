import sounddevice as sd
import numpy as np
import queue

class AudioRecorder:
    def __init__(self, samplerate=16000, channels=1):
        self.samplerate = samplerate
        self.channels = channels
        self.q = queue.Queue()

    def _callback(self, indata, frames, time, status):
        if status:
            print(f"Recording error: {status}", flush=True)
        self.q.put(indata.copy())

    def record(self, duration=None):
        """Record audio (duration in seconds). If None → continuous generator"""
        with sd.InputStream(samplerate=self.samplerate, channels=self.channels, callback=self._callback):
            if duration:
                sd.sleep(int(duration * 1000))
                return np.concatenate(list(self._consume_queue()), axis=0)
            else:
                yield from self._consume_queue()

    def _consume_queue(self):
        while True:
            yield self.q.get()
