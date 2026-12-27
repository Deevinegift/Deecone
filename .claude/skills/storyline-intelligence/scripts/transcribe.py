"""Print a timestamped transcript of a video. Run through transcribe.sh."""
import os
import subprocess
import sys

import numpy as np
import sherpa_onnx

RATE = 16000
video, cache, language = sys.argv[1:4]
model = os.path.join(cache, "sherpa-onnx-whisper-turbo")

recognizer = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=os.path.join(model, "turbo-encoder.int8.onnx"),
    decoder=os.path.join(model, "turbo-decoder.int8.onnx"),
    tokens=os.path.join(model, "turbo-tokens.txt"),
    language=language,
    num_threads=min(4, os.cpu_count() or 1),
)
raw = subprocess.run(
    ["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
    capture_output=True, check=True,
).stdout
audio = np.frombuffer(raw, dtype=np.float32)

config = sherpa_onnx.VadModelConfig()
config.sample_rate = RATE
config.silero_vad.model = os.path.join(cache, "silero_vad.onnx")
config.silero_vad.threshold = 0.35
config.silero_vad.min_silence_duration = 0.25
config.silero_vad.max_speech_duration = 12
detector = sherpa_onnx.VoiceActivityDetector(config, buffer_size_in_seconds=60)


def drain():
    while not detector.empty():
        part = detector.front
        stream = recognizer.create_stream()
        stream.accept_waveform(RATE, part.samples)
        recognizer.decode_stream(stream)
        start = part.start / RATE
        end = start + len(part.samples) / RATE
        print(f"[{start:.1f}-{end:.1f}] {stream.result.text.strip()}", flush=True)
        detector.pop()


window = config.silero_vad.window_size
for i in range(0, len(audio) - window + 1, window):
    detector.accept_waveform(audio[i:i + window])
    drain()
detector.flush()
drain()
print(f"-- end of audio at {len(audio) / RATE:.1f}s")
