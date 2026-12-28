import sys, re, numpy as np, soundfile as sf, subprocess, os
from kokoro_onnx import Kokoro
VOICES = {"SARAH": ("af_heart", 1.0), "TOM": ("am_michael", 1.0)}
# Pace marks for scripts: [slow]key idea[/slow], [quick]First and Last author, year, place[/quick], [pause]
PACE = {"slow": 0.86, "quick": 1.2, None: 1.0}
PRON = [
 (r"\bGriebel\b", "GREE-bel"), (r"\bArndt\b", "Arnt"), (r"\bHentz\b", "Hents"), (r"\bPauli\b", "POW-lee"), (r"\bMuller-Landau\b", "MULL-er LAN-dow"),
 (r"\bZweifel\b", "TSVY-fel"), (r"\bFonti\b", "FON-tee"), (r"\bRaumonen\b", "ROW-mo-nen"), (r"\bKaasalainen\b", "KAH-sa-line-en"), (r"\bDemol\b", "de-MOL"), (r"\bVerbeeck\b", "ver-BAKE"),
 (r"\bEloy\b", "EL-wah"), (r"\bShinozaki\b", "shee-no-ZAH-kee"), (r"\bFreudenberger\b", "FROY-den-ber-ger"), (r"\bSavernake\b", "SAV-er-nake"), (r"\bBulcock\b", "BULL-cock"),
 (r"\bEldridge\b", "EL-dridge"), (r"\bTongway\b", "TONG-way"), (r"\bCallitris\b", "KAL-ih-tris"), (r"\bLandcare\b", "Land-care"), (r"\blidar\b", "LIE-dar"), (r"\bcambial\b", "KAM-bee-al"),
 (r"\bGonioctena\b", "gon-ee-OCK-ten-ah"), (r"\bApanteles darthvaderi\b", "ap-an-TEE-leez darth-VAY-der-eye"),
 (r"\bpannier\b", "PAN-ee-er"), (r"\bcloelia\b", "klo-EE-lee-ah"), (r"\biNaturalist\b", "eye-Naturalist"),
 (r"\bEucBeetle\b", "Yook Beetle"), (r"\bPapadopoulou\b", "Papa-DOP-oo-loo"), (r"\bPeixoto\b", "pay-SHOW-toe"),
 (r"\bSharanowski\b", "Shara-NOFF-ski"), (r"\bNiimi\b", "nee-EE-mee"), (r"\bPrud'homme\b", "Proo-DOM"), (r"\bGautier\b", "GO-tee-ay"),
 (r"\bQuinzin\b", "kwin-ZIN"), (r"\bMardulyn\b", "MAR-doo-lin"), (r"\bJurado-Rivera\b", "hoo-RAH-doe ree-VAIR-ah"),
 (r"\bGómez-Zurita\b", "GO-mez zoo-REE-tah"), (r"\bKaltenpoth\b", "KAL-ten-pote"), (r"\bBorevitz\b", "BOR-eh-vitz"), (r"\bVogler\b", "VOH-gler"),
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
def segments(t):
    """Split a line into (pace, text) pieces; scripts without marks give one normal piece."""
    out = []
    for m in re.finditer(r"\[(slow|quick)\](.*?)\[/\1\]|\[(pause)\]|((?:(?!\[(?:slow|quick|pause)\]).)+)", t):
        if m.group(1): out.append((m.group(1), m.group(2).strip()))
        elif m.group(3): out.append(("pause", ""))
        elif m.group(4).strip(): out.append((None, m.group(4).strip()))
    return out
def main(script, out_mp3):
    tts = os.environ.get("KOKORO_DIR", "/home/user/tts")
    k = Kokoro(f"{tts}/kokoro-v1.0.onnx", f"{tts}/voices-v1.0.bin")
    sr = 24000; chunks = []
    lines = [l.strip() for l in open(script) if l.strip()]
    for l in lines:
        m = re.match(r"^(SARAH|TOM):\s*(.*)$", l)
        if not m: continue
        voice, speed = VOICES[m.group(1)]
        for mark, text in segments(m.group(2)):
            if mark == "pause":
                chunks.append(np.zeros(int(sr*0.45), dtype=np.float32)); continue
            sents = re.split(r"(?<=[.!?])\s+", fix(text))
            buf=""; parts=[]
            for s in sents:
                if len(buf)+len(s) > 350 and buf: parts.append(buf); buf=s
                else: buf = (buf+" "+s).strip()
            if buf: parts.append(buf)
            for p in parts:
                a, sr = k.create(p, voice=voice, speed=speed*PACE[mark], lang="en-us")
                chunks.append(a); chunks.append(np.zeros(int(sr*(0.25 if mark=="slow" else 0.12)), dtype=np.float32))
        chunks.append(np.zeros(int(sr*0.35), dtype=np.float32))
    audio = np.concatenate(chunks)
    wav = out_mp3.replace(".mp3", ".wav"); wav = "/tmp/"+os.path.basename(wav)
    sf.write(wav, audio, sr)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",wav,"-af","loudnorm=I=-16:TP=-1.5","-codec:a","libmp3lame","-b:a","96k","-ac","1",out_mp3], check=True)
    print(out_mp3, round(len(audio)/sr/60,1), "min")
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
