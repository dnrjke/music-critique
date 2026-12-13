import argparse
import base64
import io
import math

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly

parser = argparse.ArgumentParser(description="Join selected excerpts as base64 WAV")
parser.add_argument("path")
parser.add_argument("start", type=float)
parser.add_argument("duration", type=float)
parser.add_argument("more", nargs="*", type=float)
args = parser.parse_args()
if not 0 < args.duration <= 23 / (1 + len(args.more)):
    parser.error("Select at most 23 seconds in total per call")

parts = []
with sf.SoundFile(args.path) as source:
    rate = source.samplerate
    divisor = math.gcd(rate, 16000)
    for start in [args.start, *args.more]:
        if not 0 <= start < len(source) / rate:
            parser.error("Start outside recording")
        source.seek(int(start * rate))
        samples = source.read(max(1, round(rate * args.duration)), always_2d=True)
        parts.append(resample_poly(samples.mean(axis=1), 16000 // divisor, rate // divisor))

buffer = io.BytesIO()
sf.write(buffer, np.concatenate(parts), 16000, format="WAV", subtype="PCM_16")
print(base64.b64encode(buffer.getvalue()).decode("ascii"))
