"""Audio de un reel: analiza voz.mp3 y crea la música original de fondo.
Uso: python3 ejemplo_audio.py <voz.mp3> <carpeta_salida> <guion.txt (5 líneas, una por escena)>
Genera en la carpeta: cfg.json ({"durs":[5 duraciones], "mouth":[apertura 0-1 cada 40 ms]}),
music.wav (música original sintetizada) y mezcla.sh (comando ffmpeg para unir vídeo+voz+música).
Las escenas se parten por las 4 pausas más largas de la voz (el guion se genera con una línea por escena)."""
import sys, os, json, subprocess, wave
import numpy as np

voz, out, guion = sys.argv[1], sys.argv[2], sys.argv[3]
lineas = [l.strip() for l in open(guion, encoding='utf-8') if l.strip()]
assert len(lineas) == 5, 'el guion debe tener 5 líneas'
os.makedirs(out, exist_ok=True)
SR = 16000
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voz, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
hop = int(SR * 0.04)
n = len(x) // hop
rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(axis=1))
thr = max(0.012, rms.max() * 0.06)
speech = rms > thr
idx = np.where(speech)[0]
start, end = idx[0], idx[-1]
# pausas dentro del habla
gaps, i = [], start
while i <= end:
    if not speech[i]:
        j = i
        while j <= end and not speech[j]:
            j += 1
        gaps.append((j - i, i, j))
        i = j
    else:
        i += 1
# la boundary k va en la pausa más cercana al punto donde, por nº de letras, termina la línea k
cum = np.cumsum([len(l) for l in lineas]) / sum(len(l) for l in lineas)
cands = [g for g in gaps if g[0] >= 3]  # pausas de >=120 ms
if len(cands) < 4:
    sys.exit('No se encuentran 4 pausas entre escenas: revisa el audio')
cuts = [0.0]
for k in range(4):
    objetivo = start + cum[k] * (end - start)
    g = min(cands, key=lambda c: abs((c[1] + c[2]) / 2 - objetivo))
    cuts.append(float((g[1] + g[2]) / 2 * 0.04))
cuts.append(float(end * 0.04 + 0.9))
durs = [round(cuts[k + 1] - cuts[k], 2) for k in range(5)]
total = round(sum(durs), 2)
# apertura de boca (0-1) suavizada
m = np.clip(rms / (rms.max() * 0.7), 0, 1)
m = np.convolve(m, [0.25, 0.5, 0.25], mode='same')
json.dump({'durs': durs, 'mouth': [round(float(v), 3) for v in m]}, open(f'{out}/cfg.json', 'w'))

# música original: pad de acordes + arpegio suave (Am-F-C-G), duración total+1 s
dur = total + 1.0
t = np.arange(int(44100 * dur)) / 44100
chords = [(220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7)]
mus = np.zeros_like(t)
seg = 4.0
for k, ch in enumerate(chords * int(dur // 16 + 2)):
    a, b = k * seg, (k + 1) * seg
    mask = (t >= a) & (t < b)
    if not mask.any():
        continue
    tt = t[mask] - a
    env = np.minimum(1, tt / 0.6) * np.minimum(1, (seg - tt) / 0.6)
    for f in ch:
        mus[mask] += 0.10 * env * np.sin(2 * np.pi * f * t[mask])
    for q, f in enumerate(ch * 2):
        ts = tt - q * 0.5
        e = np.where(ts > 0, np.exp(-ts * 4), 0)
        mus[mask] += 0.06 * e * np.sin(2 * np.pi * f * 2 * t[mask])
mus /= max(1e-6, np.abs(mus).max())
with wave.open(f'{out}/music.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
    w.writeframes((mus * 0.9 * 32767).astype(np.int16).tobytes())

open(f'{out}/mezcla.sh', 'w').write(
    f'ffmpeg -y -i reel_mudo.mp4 -i {os.path.abspath(voz)} -i {out}/music.wav -filter_complex '
    f'"[1:a]volume=1.0[v];[2:a]volume=0.16[m];[v][m]amix=inputs=2:duration=first:normalize=0,'
    f'afade=t=out:st={max(0, total - 0.9)}:d=0.9[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest reel.mp4\n')
print('durs', durs, 'total', total)
