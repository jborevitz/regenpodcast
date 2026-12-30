"""Quick render with Piper voices, about ten times faster than make_audio.py on two processor cores.

Use when an episode is needed in minutes and the Kokoro voices would take too long. Same script marks, same pronunciations.
    pip install piper-tts soundfile numpy        # and ffmpeg
    PIPER_DIR=folder python3 make_audio_fast.py scripts/epNN.txt audio/EpNN.mp3
PIPER_DIR holds vits-piper-en_US-lessac-medium and vits-piper-en_US-ryan-medium, unpacked from the
sherpa-onnx GitHub release `tts-models`.
"""
import os, re, sys, glob, subprocess, numpy as np, soundfile as sf
sys.modules.setdefault("kokoro_onnx", type(sys)("kokoro_onnx")); sys.modules["kokoro_onnx"].Kokoro = None
from make_audio import PACE, fix, segments
from piper import PiperVoice, SynthesisConfig
DIR = os.environ.get("PIPER_DIR", "/home/claude/tts")
VOICES = {"SARAH": ("vits-piper-en_US-lessac-medium", 1.04), "TOM": ("vits-piper-en_US-ryan-medium", 1.08)}   # second number: length, higher is slower
def main(script, out):
    v = {k: PiperVoice.load(glob.glob(f"{DIR}/{d}/*.onnx")[0]) for k, (d, _) in VOICES.items()}
    sr = 22050; a = []; gap = lambda s: a.append(np.zeros(int(sr*s), np.float32))
    for l in open(script):
        m = re.match(r"^(SARAH|TOM):\s*(.*)$", l.strip())
        if not m:
            if not l.strip(): gap(.5)
            continue
        for mark, text in segments(m.group(2)):
            if mark == "pause": gap(.45); continue
            for c in v[m.group(1)].synthesize(fix(text), SynthesisConfig(length_scale=VOICES[m.group(1)][1]/PACE[mark])):
                assert c.sample_rate == sr; a.append(c.audio_float_array.astype(np.float32)); gap(.25 if mark == "slow" else .16)
        gap(.25)
    x = np.concatenate(a); wav = "/tmp/"+os.path.basename(out)+".wav"; sf.write(wav, x, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-codec:a", "libmp3lame", "-b:a", "96k", "-ac", "1", out], check=True)
    print(out, round(len(x)/sr/60, 1), "min")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
