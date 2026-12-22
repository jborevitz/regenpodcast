import sys, re, numpy as np, soundfile as sf, subprocess, os
from kokoro_onnx import Kokoro
VOICES = {"SARAH": ("af_heart", 1.0), "TOM": ("am_michael", 1.0)}
PRON = [
 (r"\bParopsisterna\b", "pa-ROP-sis-TER-na"), (r"\bparopsines\b", "pa-ROP-sines"), (r"\bparopsine\b", "pa-ROP-sine"),
 (r"\bParopsis\b", "pa-ROP-sis"), (r"\bChrysophtharta\b", "kris-off-THAR-ta"), (r"\bChrysomelidae\b", "kris-oh-MEL-ih-dee"),
 (r"\bChrysomelinae\b", "kris-oh-mel-EYE-nee"), (r"\bChrysomelina\b", "kris-oh-mel-EYE-na"), (r"\bGonipterus\b", "go-NIP-ter-us"),
 (r"\bEadya\b", "EE-dee-ya"), (r"\bSymphyomyrtus\b", "sim-fee-oh-MER-tus"), (r"\bnitens\b", "NIT-ens"),
 (r"\bMonaro\b", "Mon-AIR-oh"), (r"\bKosciuszko\b", "kozzy-OSS-ko"), (r"\bBombala\b", "bom-BAH-la"),
 (r"\bNgarigo\b", "Nah-ree-go"), (r"\bCooma\b", "Coo-mah"), (r"\bWodonga\b", "wo-DONG-ga"),
 (r"\bACCUs\b", "A C C U's"), (r"\bACCU\b", "A C C U"), (r"\bNDWI\b", "N D W I"), (r"\bTERN\b", "Tern"),
 (r"\bThemeda\b", "THEM-eh-da"), (r"\bPoa\b", "Poe-ah"), (r"\bBerridale\b", "Berry-dale"),
 (r"\bAdaminaby\b", "Adda-MIN-ah-bee"), (r"\bJindabyne\b", "JIN-da-bine"), (r"\bSAMGeo\b", "Sam Geo"),
 (r"\bPaddockTS\b", "Paddock T S"), (r"\bEMI\b", "E M I"), (r"\bLLS\b", "L L S"),
]
def fix(t):
    for a,b in PRON: t = re.sub(a,b,t)
    return t
def main(script, out_mp3):
    k = Kokoro("/home/user/tts/kokoro-v1.0.onnx", "/home/user/tts/voices-v1.0.bin")
    sr = 24000; chunks = []
    lines = [l.strip() for l in open(script) if l.strip()]
    for l in lines:
        m = re.match(r"^(SARAH|TOM):\s*(.*)$", l)
        if not m: continue
        voice, speed = VOICES[m.group(1)]
        text = fix(m.group(2))
        sents = re.split(r"(?<=[.!?])\s+", text)
        buf=""; parts=[]
        for s in sents:
            if len(buf)+len(s) > 350 and buf: parts.append(buf); buf=s
            else: buf = (buf+" "+s).strip()
        if buf: parts.append(buf)
        for p in parts:
            a, sr = k.create(p, voice=voice, speed=speed, lang="en-us")
            chunks.append(a); chunks.append(np.zeros(int(sr*0.15), dtype=np.float32))
        chunks.append(np.zeros(int(sr*0.35), dtype=np.float32))
    audio = np.concatenate(chunks)
    wav = out_mp3.replace(".mp3", ".wav"); wav = "/tmp/"+os.path.basename(wav)
    sf.write(wav, audio, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",wav,"-af","loudnorm=I=-16:TP=-1.5","-codec:a","libmp3lame","-b:a","96k","-ac","1",out_mp3], check=True)
    print(out_mp3, round(len(audio)/sr/60,1), "min")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
