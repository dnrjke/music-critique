# Local excerpts

Use this route only when the host accepts audio from tool results. A player on the user's desktop alone cannot deliver audio to the model.

From the skill directory, install NumPy, SciPy and SoundFile with `python -m pip install -r scripts/requirements.txt`. Use `python3` or `py` where appropriate. Then run the helper using an argument array where supported. Quote paths for the actual shell. Never interpolate unchecked filenames into code.

```sh
python scripts/listen.py "track.flac" 0 22
python scripts/listen.py "track.flac" 14 5 49 86 134
```

Arguments are file, first start in seconds, duration **per excerpt**, then optional starts. The second example joins four five-second excerpts in order. The helper caps total requested duration at 23 seconds. This is a helper setting. At EOF the last excerpt can be shorter. For a full pass advance by the duration or slightly less until EOF.

The helper writes base64 WAV to stdout. Capture it privately. In hosts exposing functions.exec with tools.exec_command and audio(), adapt this example to an appropriately quoted command.

```js
const r = await tools.exec_command({cmd, max_output_tokens: 1000000})
if (r.exit_code === 0 && r.output.trim().startsWith("UklG")) {
  audio({type: "audio", mimeType: "audio/wav", data: r.output.trim()})
} else {
  text("Could not extract audio.")
}
```

Check the resulting audio block. Retry omitted clips with shorter durations. Never paste encoded audio into chat. Mixing channels may cancel sounds and 16 kHz removes high frequencies. Use a native stereo attachment if supported to check those details. Otherwise leave them open.

To filter a transcript before reading, use Python with the relevant message numbers in skip. The preface and the included listener note remain available.

```python
from pathlib import Path
import re
skip = {"09", "12", "15", "23"}
s = Path("references/origin.en.md").read_text(encoding="utf-8")
for part in re.split(r"(?m)(?=^\*\*\d\d · )", s):
    if part[2:4] not in skip:
        print(part)
```
