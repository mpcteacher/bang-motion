"""Buat data subtitle (per potongan kalimat + waktu tiap kata) dari VO final.

Pemakaian: python3 -I mksubs.py <vo.m4a> <teks-vo.txt> <keluaran.js> <model_dir> [words.json INS]
- words.json + INS (opsional): transkripsi audio ASLI ElevenLabs (tools/tr.py) dan daftar jeda
                 yang disisipkan, mis. "10.95:3,15.45:3" — dipakai bila transkripsi audio final
                 melewatkan kata; waktu kata digeser sesuai jeda.
- teks-vo.txt  : teks yang BENAR-BENAR diucapkan VO (ejaan benar); satu baris = satu
                 kalimat/potongan; baris boleh dipotong lagi otomatis bila terlalu panjang.
- Waktu kata   : dari faster-whisper (word timestamps) pada audio final, diselaraskan ke
                 teks dengan difflib; kata yang jatuh di dalam hening digeser ke ujung hening.
Keluaran: `const SUBS=[{t0,t1,w:[[kata,t],...]},...];`
"""
import sys, json, re, subprocess, tempfile, os, wave, difflib
import numpy as np

vo, txt, out, model_dir = sys.argv[1:5]
MAXC = 44  # karakter maksimum per potongan (±2 baris)

tmp = tempfile.mkdtemp()
w16 = os.path.join(tmp, 'v16.wav')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', vo, '-ar', '16000', '-ac', '1', w16], check=True)
w = wave.open(w16); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
dur = len(a) / 16000

# hening (−45 dB, ≥0,15 dtk)
sd = subprocess.run(['ffmpeg', '-hide_banner', '-i', w16, '-af', 'silencedetect=noise=-45dB:d=0.15', '-f', 'null', '-'],
                    capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', sd)]
en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', sd)]
sil = list(zip(st, en + [dur] * (len(st) - len(en))))
# gabungkan potongan hening yang hanya dipisah celah pendek (<0,1 dtk; napas/derau kecil)
_m = []
for s0, s1 in sil:
    if _m and s0 - _m[-1][1] < .1:
        _m[-1] = (_m[-1][0], s1)
    else:
        _m.append((s0, s1))
sil = _m

if len(sys.argv) > 6:
    ins = [tuple(map(float, x.split(':'))) for x in sys.argv[6].split(',') if x]
    # kata yang ujungnya melewati titik sisipan = kata SESUDAH jeda (whisper memulainya terlalu awal)
    sh = lambda t, e: sum(d for ti, d in ins if t >= ti or (e > ti + .05 and t > ti - .35))
    ww = [(w['w'].strip(), w['s'] + sh(w['s'], w['e']), w['e'] + sh(w['s'], w['e'])) for seg in json.load(open(sys.argv[5])) for w in seg['words']]
else:
    from faster_whisper import WhisperModel
    m = WhisperModel(model_dir, device='cpu', compute_type='int8')
    segs, _ = m.transcribe(a, language='id', word_timestamps=True)
    ww = [(x.word.strip(), x.start, x.end) for s in segs for x in s.words]

def norm(s):
    if s.strip().endswith('%') and len(s.strip()) > 1:
        s = s.strip()[:-1]
    if '/' in s:
        s = s.split('/')[0]
    if s.strip() in ('+', '=', '×', '÷'):
        return {'+': 'tambah', '=': 'sama', '×': 'kali', '÷': 'bagi'}[s.strip()]
    s = s.lower().replace('-', '')
    s = re.sub(r'[^0-9a-z₀-₉]', '', s)
    return {'coklat': 'cokelat', 'berreaksi': 'bereaksi', 'z': 'zat'}.get(s, s)

# potongan teks
chunks = []
for line in open(txt, encoding='utf-8').read().split('\n'):
    line = line.strip()
    if not line:
        continue
    sents = re.split(r'(?<=[.!?])\s+', line)   # titik di dalam angka (5.712) tidak memecah
    for s in sents:
        s = s.strip()
        if not s:
            continue
        if len(s) <= MAXC:
            chunks.append(s); continue
        parts = re.split(r'(?<=,)\s+', s)          # pecah di koma
        buf = ''
        for p in parts:
            if buf and len(buf) + 1 + len(p) > MAXC:
                chunks.append(buf); buf = p
            else:
                buf = (buf + ' ' + p).strip()
        if buf:
            chunks.append(buf)
# potongan yang masih terlalu panjang: pecah di tengah kata
fin = []
for c in chunks:
    ws = c.split()
    while len(' '.join(ws)) > MAXC + 8:
        k = len(ws) // 2
        fin.append(' '.join(ws[:k])); ws = ws[k:]
    fin.append(' '.join(ws))
chunks = fin

disp = [(ci, wd) for ci, c in enumerate(chunks) for wd in c.split()]
A = [norm(d[1]) for d in disp]
Bn = [norm(x[0]) for x in ww]
tm = [None] * len(disp); te = [None] * len(disp)
sm = difflib.SequenceMatcher(None, A, Bn, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2 - i1):
            tm[i1 + k] = ww[j1 + k][1]; te[i1 + k] = ww[j1 + k][2]
    elif tag == 'replace' and j2 > j1:
        t0, t1 = ww[j1][1], ww[j2 - 1][2]
        n = i2 - i1
        for k in range(n):
            tm[i1 + k] = t0 + (t1 - t0) * k / n; te[i1 + k] = t0 + (t1 - t0) * (k + 1) / n
# isi yang kosong dengan interpolasi
known = [i for i, t in enumerate(tm) if t is not None]
for i in range(len(tm)):
    if tm[i] is None:
        lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
        if lo is None: tm[i] = tm[hi] - .3 * (hi - i)
        elif hi is None: tm[i] = te[lo] + .3 * (i - lo)
        else: tm[i] = tm[lo] + (tm[hi] - tm[lo]) * (i - lo) / (hi - lo)
        te[i] = tm[i] + .3
# geser kata yang jatuh di dalam hening ke ujung hening
for i, t in enumerate(tm):
    for s0, s1 in sil:
        if s0 - .02 <= t < s1:
            tm[i] = s1; break
# kata pertama tiap potongan: bila ada hening yang berakhir sedikit sesudahnya, kata itu
# sebenarnya dimulai di ujung hening tersebut (whisper cenderung terlalu awal)
firsts = {min(i for i, d in enumerate(disp) if d[0] == ci) for ci in range(len(chunks))}
for i in sorted(firsts):
    prev = tm[i - 1] if i > 0 else -1
    cand = [s1 for s0, s1 in sil if tm[i] - .05 < s1 <= tm[i] + .75 and s0 > prev]
    if cand:
        tm[i] = min(cand)
for i in range(1, len(tm)):
    tm[i] = max(tm[i], tm[i - 1] + .05)

subs = []
for ci, c in enumerate(chunks):
    idx = [i for i, d in enumerate(disp) if d[0] == ci]
    subs.append({'t0': round(tm[idx[0]] - .08, 2), 'end': te[idx[-1]], 'w': [[disp[i][1], round(tm[i], 2)] for i in idx]})
for i, s in enumerate(subs):
    nxt = subs[i + 1]['t0'] if i + 1 < len(subs) else None
    t1 = s['end'] + .45
    if nxt is not None and nxt - t1 < .7:
        t1 = nxt
    if nxt is not None:
        t1 = min(t1, nxt)
    s['t1'] = round(t1, 2); del s['end']
open(out, 'w', encoding='utf-8').write('const SUBS=' + json.dumps(subs, ensure_ascii=False) + ';\n')
for s in subs:
    print(f"{s['t0']:6.2f}-{s['t1']:6.2f}  " + ' '.join(f"{w}@{t:.2f}" for w, t in s['w']))
