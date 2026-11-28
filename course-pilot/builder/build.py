#!/usr/bin/env python3
"""Build the lesson video from segments.py.

  python build.py                 # synthetic voice for any segment without your own recording
  python build.py --voice edge    # use Microsoft's Azerbaijani neural voice (needs internet + edge-tts)

Per segment the voice clip is taken from, in order:
  voice/own/<id>.wav (or .mp3/.m4a)   your own recording, if present
  voice/synthetic-piper/<id>.wav      generated synthetic clip (made if missing)
  (voice/synthetic-edge-<voice name>/<id>.wav with --voice edge)
"""
import argparse, json, os, re, subprocess, sys, wave, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pygments.lexers import PythonLexer
from pygments.token import Token

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from segments import SEGMENTS
from pronunciation import expand

W, H, FPS = 1920, 1080, 25
COURSE = "Python for SDETs  ·  Modul 1: pytest əsasları"

# ---------- fonts & colours ----------
def font(names, size):
    for n in names:
        for d in [os.path.join(HERE, "fonts"), "/usr/share/fonts", "C:/Windows/Fonts", "/Library/Fonts"]:
            for root, _, files in os.walk(d):
                if n in files:
                    return ImageFont.truetype(os.path.join(root, n), size)
    return ImageFont.load_default(size)
SANS = ["Inter-Regular.otf", "Inter-Regular.ttf", "InterVariable.ttf", "DejaVuSans.ttf", "Arial.ttf"]
SANS_B = ["Inter-SemiBold.otf", "Inter-SemiBold.ttf", "Inter-Bold.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf"]
MONO = ["DejaVuSansMono.ttf", "Consolas.ttf", "consola.ttf"]
MONO_B = ["DejaVuSansMono-Bold.ttf", "consolab.ttf"]
BG = (13, 17, 23); PANEL = (22, 27, 34); BAR = (33, 38, 46); BORDER = (48, 54, 61)
FG = (230, 237, 243); DIM = (139, 148, 158); ACCENT = (88, 166, 255); GREEN = (63, 185, 80)
RED = (248, 81, 73); YELLOW = (227, 179, 65); FOCUS = (56, 139, 253, 50)
TOK = {Token.Keyword: (255, 123, 114), Token.Keyword.Namespace: (255, 123, 114), Token.Name.Function: (210, 168, 255),
       Token.Name.Class: (255, 166, 87), Token.Name.Builtin: (121, 192, 255), Token.String: (165, 214, 255),
       Token.Literal.String: (165, 214, 255), Token.Comment: (139, 148, 158), Token.Number: (121, 192, 255),
       Token.Literal.Number: (121, 192, 255), Token.Operator: (255, 123, 114), Token.Name.Decorator: (210, 168, 255),
       Token.Keyword.Constant: (121, 192, 255)}
def tokcolor(t):
    while t is not None:
        if t in TOK: return TOK[t]
        t = t.parent
    return FG

F = dict(course=font(SANS, 26), section=font(SANS_B, 40), title=font(SANS_B, 92), sub=font(SANS, 44),
         head=font(SANS_B, 60), bullet=font(SANS, 44), note=font(SANS_B, 34), win=font(SANS, 24),
         code=font(MONO, 31), term=font(MONO, 27), cell=font(MONO_B, 40), cell2=font(SANS, 40), cell2b=font(SANS_B, 40), cellm=font(MONO, 38))

# ---------- voice ----------
def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()

def to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "22050", dst], check=True)

def run_edge_tts(cmd, tries=5):
    """Run edge-tts, retrying with backoff: Microsoft's voice service sometimes drops the connection."""
    import time
    for n in range(1, tries + 1):
        r = subprocess.run(cmd)
        if r.returncode == 0:
            return
        if n == tries:
            raise SystemExit(f"edge-tts failed {tries} times in a row; check the internet connection and run again")
        wait = 2 ** n
        print(f"edge-tts failed (try {n} of {tries}), retrying in {wait} s ...", flush=True)
        time.sleep(wait)

def make_voice(engine, edge_voice):
    own = os.path.join(HERE, "voice", "own"); syn = os.path.join(HERE, "voice", "synthetic-" + (engine if engine == "piper" else "edge-" + edge_voice))
    act = os.path.join(HERE, "voice", "_active"); os.makedirs(syn, exist_ok=True); os.makedirs(act, exist_ok=True)
    os.makedirs(own, exist_ok=True)
    piper_voice = None
    clips = []
    for s in SEGMENTS:
        mine = [os.path.join(own, s["id"] + e) for e in (".wav", ".mp3", ".m4a")]
        mine = [m for m in mine if os.path.exists(m)]
        out = os.path.join(act, s["id"] + ".wav")
        if mine:
            to_wav(mine[0], out); src = "own"
        else:
            sp = os.path.join(syn, s["id"] + ".wav")
            say = expand(s["say"])
            # each clip keeps the text it was made from beside it; a changed text or respelling remakes the clip
            said = sp[:-4] + ".txt"
            stale = os.path.exists(sp) and os.path.exists(said) and open(said, encoding="utf-8").read() != say
            if stale or not os.path.exists(sp):
                if engine == "edge":
                    mp3 = sp[:-4] + ".mp3"
                    run_edge_tts([sys.executable, "-m", "edge_tts", "--voice", edge_voice, "--rate=-5%", "--text", say,
                                  "--write-media", mp3])
                    tmp = sp + ".tmp.wav"; to_wav(mp3, tmp); os.remove(mp3)
                    # add 0.15 s lead and 0.45 s tail like the piper clips
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-af",
                                    "adelay=150,apad=pad_dur=0.45", sp], check=True); os.remove(tmp)
                else:
                    import tts_piper_az as tts
                    from piper import PiperVoice
                    if piper_voice is None:
                        piper_voice = PiperVoice.load(os.path.join(HERE, "voices", "tr_TR-dfki-medium.onnx"))
                    tts.synth(piper_voice, say, sp)
                with open(said, "w", encoding="utf-8") as fh: fh.write(say)
            shutil.copy(sp, out); src = "synthetic"
        clips.append(dict(id=s["id"], path=out, dur=wav_len(out), source=src))
    return clips

# ---------- text helpers ----------
def tw(d, txt, f): return d.textlength(txt, font=f)

def wrap(d, txt, f, maxw):
    words, lines, cur = txt.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(d, t, f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def rr(d, box, r, fill, outline=None):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=2 if outline else 0)

# ---------- scene drawing ----------
PX0, PY0, PX1, PY1 = 90, 140, 1830, 840

def chrome(img, d, section):
    d.text((90, 38), COURSE, font=F["course"], fill=DIM)
    if section: d.text((90, 72), section, font=F["section"], fill=FG)
    d.text((W - 90 - tw(d, "rufatmalikov.com", F["course"]), 38), "rufatmalikov.com", font=F["course"], fill=DIM)

def window(d, title):
    rr(d, (PX0, PY0, PX1, PY1), 18, PANEL, BORDER)
    d.rounded_rectangle((PX0, PY0, PX1, PY0 + 52), 18, fill=BAR)
    d.rectangle((PX0, PY0 + 34, PX1, PY0 + 52), fill=BAR)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse((PX0 + 24 + i * 30, PY0 + 18, PX0 + 40 + i * 30, PY0 + 34), fill=c)
    d.text(((PX0 + PX1) / 2 - tw(d, title, F["win"]) / 2, PY0 + 12), title, font=F["win"], fill=DIM)

def note_pill(d, text, alpha=1.0):
    if not text or alpha <= 0: return
    f = F["note"]; w_ = tw(d, text, f) + 90
    x0 = (W - w_) / 2; y0 = 862
    col = tuple(int(BG[i] + (c - BG[i]) * alpha) for i, c in enumerate((31, 58, 96)))
    rr(d, (x0, y0, x0 + w_, y0 + 72), 36, col, None)
    d.ellipse((x0 + 26, y0 + 28, x0 + 42, y0 + 44), fill=tuple(int(BG[i] + (c - BG[i]) * alpha) for i, c in enumerate(YELLOW)))
    d.text((x0 + 58, y0 + 15), text, font=f, fill=tuple(int(BG[i] + (c - BG[i]) * alpha) for i, c in enumerate(FG)))

def code_tokens(src):
    out = []  # list of (char, colour)
    for ttype, val in PythonLexer().get_tokens(src):
        c = tokcolor(ttype)
        out += [(ch, c) for ch in val]
    if out and out[-1][0] == "\n" and not src.endswith("\n"): out.pop()
    return out

LH_CODE, CW_CODE = 44, None
def draw_code(img, d, src, shown, focus=None, cursor=True, t=0.0):
    toks = code_tokens(src)
    shown = min(shown, len(toks))
    lines = [[]]
    for ch, c in toks[:shown]:
        if ch == "\n": lines.append([])
        else: lines[-1].append((ch, c))
    total_lines = src.count("\n") + 1
    vis = int((PY1 - PY0 - 52 - 40) / LH_CODE)
    cur_line = len(lines) - 1
    all_lines = src.split("\n")
    focus_idx = None
    if focus:
        for i, l in enumerate(all_lines):
            if focus in l: focus_idx = i; break
    anchor = focus_idx if focus_idx is not None else cur_line
    top = max(0, min(anchor - vis + 3, total_lines - vis)) if total_lines > vis else 0
    if focus_idx is not None and total_lines > vis: top = max(0, min(focus_idx - vis // 2, total_lines - vis))
    cw = tw(d, "M", F["code"])
    x0, y0 = PX0 + 110, PY0 + 52 + 24
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for li in range(top, min(top + vis, total_lines)):
        y = y0 + (li - top) * LH_CODE
        if focus_idx is not None and li == focus_idx:
            od.rectangle((PX0 + 2, y - 4, PX1 - 2, y + LH_CODE - 6), fill=FOCUS)
        if li <= cur_line:
            d.text((PX0 + 30, y), f"{li + 1:>3}", font=F["code"], fill=(72, 79, 88))
    img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    for li in range(top, min(top + vis, len(lines))):
        y = y0 + (li - top) * LH_CODE
        x = x0
        for ch, c in lines[li]:
            d.text((x, y), ch, font=F["code"], fill=c); x += cw
        if cursor and li == cur_line and int(t * 2) % 2 == 0:
            d.rectangle((x + 2, y + 2, x + cw * 0.55, y + 36), fill=ACCENT)
    if total_lines > vis:  # scroll hint
        h = (PY1 - PY0 - 70) * vis / total_lines; yy = PY0 + 60 + (PY1 - PY0 - 70) * top / total_lines
        d.rounded_rectangle((PX1 - 14, yy, PX1 - 8, yy + h), 3, fill=BORDER)
    return d

LH_TERM = 35
def term_color(line):
    if re.search(r"\bPASSED\b|\bpassed\b", line) and "failed" not in line: return GREEN
    if re.search(r"FAILED|failed|^E\s|AssertionError|^>|!!!", line): return RED
    if line.startswith("=") or line.startswith("_"): return DIM
    return FG

def draw_term(img, d, cmd, out_lines, cmd_chars, n_lines, focus=None, t=0.0):
    x0, y0 = PX0 + 34, PY0 + 52 + 22
    vis = int((PY1 - PY0 - 52 - 34) / LH_TERM)
    rows = [("prompt", cmd[:cmd_chars])] + [("out", l) for l in out_lines[:n_lines]]
    top = max(0, len(rows) - vis)
    if focus and n_lines >= len(out_lines):
        fi = next((i + 1 for i, l in enumerate(out_lines) if focus in l), None)
        if fi is not None and fi >= top + vis: top = fi - vis + 2
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i, (kind, txt) in enumerate(rows[top:top + vis]):
        y = y0 + i * LH_TERM
        if kind == "out" and focus and focus in txt and n_lines >= len(out_lines):
            od.rectangle((PX0 + 4, y - 3, PX1 - 4, y + LH_TERM - 3), fill=(227, 179, 65, 55))
    img.alpha_composite(ov); d = ImageDraw.Draw(img)
    for i, (kind, txt) in enumerate(rows[top:top + vis]):
        y = y0 + i * LH_TERM
        if kind == "prompt":
            p = "(.venv) python-sdet $ "
            d.text((x0, y), p, font=F["term"], fill=GREEN)
            xx = x0 + tw(d, p, F["term"])
            d.text((xx, y), txt, font=F["term"], fill=FG)
            if cmd_chars < len(cmd) or n_lines == 0:
                if int(t * 2) % 2 == 0:
                    cx = xx + tw(d, txt, F["term"]); d.rectangle((cx + 2, y + 2, cx + 13, y + 26), fill=FG)
        else:
            d.text((x0, y), txt, font=F["term"], fill=term_color(txt))
    return d

def ease(x): return 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3

class Scene:
    def __init__(self, seg, dur, prev_seg):
        self.s = seg["scene"]; self.dur = dur; self.seg = seg
        if self.s["type"] == "code":
            self.src = open(os.path.join(HERE, "lesson", self.s["file"])).read().rstrip("\n")
            self.nchars = len(code_tokens(self.src))
        if self.s["type"] == "term":
            lines = open(os.path.join(HERE, "outputs", self.s["out"] + ".txt")).read().rstrip("\n").split("\n")
            self.cmd, self.out = lines[0], lines[1:]

    def frame(self, t):
        img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
        s = self.s; typ = s["type"]
        chrome(img, d, s.get("section", ""))
        if typ == "title":
            a = ease(t / 0.8)
            col = tuple(int(BG[i] + (FG[i] - BG[i]) * a) for i in range(3))
            d.text((W / 2 - tw(d, s["sub"], F["sub"]) / 2, 400), s["sub"], font=F["sub"], fill=ACCENT)
            d.text((W / 2 - tw(d, s["title"], F["title"]) / 2, 470), s["title"], font=F["title"], fill=col)
            lw = 520 * ease(t / 1.2); d.rectangle((W / 2 - lw / 2, 610, W / 2 + lw / 2, 616), fill=ACCENT)
        elif typ in ("note", "table"):
            rr(d, (PX0, PY0, PX1, PY1), 18, PANEL, BORDER)
            d.text((PX0 + 70, PY0 + 50), s["heading"], font=F["head"], fill=FG)
            items = s.get("bullets") or s.get("rows")
            step = max(0.35, min(1.2, (self.dur * 0.7) / len(items)))
            for i, it in enumerate(items):
                a = ease((t - 0.4 - i * step) / 0.4)
                if a <= 0: continue
                y = PY0 + 170 + i * (88 if typ == "table" else 86)
                fade = lambda c: tuple(int(PANEL[k] + (c[k] - PANEL[k]) * a) for k in range(3))
                if typ == "note":
                    d.ellipse((PX0 + 80, y + 18, PX0 + 96, y + 34), fill=fade(ACCENT))
                    d.text((PX0 + 125, y), it, font=F["bullet"], fill=fade(FG))
                else:
                    mc = s.get("mono_col", 0)
                    d.text((PX0 + 80, y), it[0], font=F["cell"] if mc == 0 else F["cell2b"], fill=fade(ACCENT))
                    d.text((PX0 + 620, y), it[1], font=F["cell2"] if mc == 0 else F["cellm"], fill=fade(FG))
                    d.line((PX0 + 70, y + 70, PX1 - 70, y + 70), fill=fade(BORDER), width=2)
        elif typ == "code":
            window(d, s["file"] + "  —  python-sdet")
            if s.get("hold"):
                d = draw_code(img, d, self.src, self.nchars, focus=s.get("focus"), cursor=False, t=t)
            else:
                type_end = max(1.5, self.dur * 0.78)
                shown = int(self.nchars * min(1, max(0, (t - 0.3) / type_end)))
                d = draw_code(img, d, self.src, shown, cursor=True, t=t)
        elif typ == "term":
            window(d, "Terminal  —  python-sdet")
            ct = min(1.4, 0.05 * len(self.cmd))
            cmd_chars = int(len(self.cmd) * min(1, max(0, (t - 0.3) / ct)))
            n = 0 if t < 0.3 + ct + 0.25 else int(len(self.out) * min(1, (t - 0.55 - ct) / 0.7)) + 1
            d = draw_term(img, d, self.cmd, self.out, cmd_chars, min(n, len(self.out)), focus=s.get("focus"), t=t)
        if s.get("note"):
            note_pill(d, s["note"], ease((t - 0.8) / 0.5))
        return img.convert("RGB")

# ---------- subtitles ----------
def split_sentences(txt):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-ZƏÖÜÇŞĞIİА-ЯЁa-z0-9\"«-])", txt.strip())
    out = []
    for p in parts:
        while len(p) > 90:  # split long sentences at a comma or colon near the middle
            cands = [m.end() for m in re.finditer(r"[,:]\s", p)]
            if not cands: break
            cut = min(cands, key=lambda c: abs(c - len(p) / 2)); out.append(p[:cut].strip()); p = p[cut:].strip()
        out.append(p)
    merged = []  # join very short sentences ("Salam!") with the next one so no cue flashes by
    for p in out:
        if merged and len(merged[-1]) < 22:
            merged[-1] = merged[-1] + " " + p
        else:
            merged.append(p)
    return merged

def wrap2(txt, n=46):
    if len(txt) <= n: return txt
    words = txt.split(); best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        sc = max(len(a), len(b))
        if best is None or sc < best[0]: best = (sc, a + "\n" + b)
    return best[1]

def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def write_srt(lang, timeline, path):
    cues = []
    for seg, (st, dur) in zip(SEGMENTS, timeline):
        lead, tail = 0.15, 0.4
        parts = split_sentences(seg[lang]); total = sum(len(p) for p in parts)
        t = st + lead; span = max(0.5, dur - lead - tail)
        for p in parts:
            d_ = span * len(p) / total
            cues.append((t, t + d_, wrap2(p))); t += d_
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")

# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", choices=["piper", "edge"], default="edge")
    ap.add_argument("--edge-voice", default="az-AZ-BabekNeural")
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--only-audio", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    clips = make_voice(a.voice, a.edge_voice)
    timeline, t = [], 0.0
    for c in clips: timeline.append((t, c["dur"])); t += c["dur"]
    total = t
    # timing file
    json.dump([dict(id=c["id"], start=round(st, 3), end=round(st + c["dur"], 3), voice=c["source"],
                    az=s["az"], say=expand(s["say"]), ru=s["ru"], en=s["en"], scene=s["scene"])
               for c, (st, _), s in zip(clips, timeline, SEGMENTS)],
              open(os.path.join(a.out, "segments.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for lang in ("az", "ru", "en"):
        write_srt(lang, timeline, os.path.join(a.out, f"lesson.{lang}.srt"))
    # narration track
    lst = os.path.join(a.out, "_concat.txt")
    with open(lst, "w") as f:
        for c in clips: f.write(f"file '{c['path']}'\n")
    narr = os.path.join(a.out, "narration.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "44100", narr], check=True)
    os.remove(lst)
    if a.only_audio: return
    # video frames -> ffmpeg
    silent = os.path.join(a.out, "_video.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "24",
                           "-tune", "stillimage", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    nframes = int(round(total * FPS)); seg_i = 0; scenes = {}; prev_last = None; XF = 8
    cache_key, cache = None, None
    for fi in range(nframes):
        tt = fi / FPS
        while seg_i + 1 < len(timeline) and tt >= timeline[seg_i + 1][0]:
            seg_i += 1
        st, dur = timeline[seg_i]
        if seg_i not in scenes:
            scenes = {seg_i: Scene(SEGMENTS[seg_i], dur, None)}
        local = tt - st
        # static after animations settle: reuse frame (no blinking cursor once typing ends in hold/term)
        img = scenes[seg_i].frame(local)
        # crossfade at scene change (skip when the same code file just continues)
        prev = SEGMENTS[seg_i - 1]["scene"] if seg_i else None
        cont = prev and prev.get("file") and prev.get("file") == SEGMENTS[seg_i]["scene"].get("file")
        if seg_i and not cont and local < XF / FPS and prev_last is not None:
            img = Image.blend(prev_last, img, (local * FPS + 1) / (XF + 1))
        if seg_i + 1 < len(timeline) and tt + 1 / FPS >= timeline[seg_i + 1][0]:
            prev_last = img
        ff.stdin.write(img.tobytes())
        if fi % (FPS * 30) == 0: print(f"  frame {fi}/{nframes}", flush=True)
    ff.stdin.close(); ff.wait()
    final = os.path.join(a.out, "lesson.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", narr,
                    "-i", os.path.join(a.out, "lesson.az.srt"), "-i", os.path.join(a.out, "lesson.ru.srt"),
                    "-i", os.path.join(a.out, "lesson.en.srt"),
                    "-map", "0:v", "-map", "1:a", "-map", "2", "-map", "3", "-map", "4",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ac", "1", "-c:s", "mov_text",
                    "-metadata:s:a:0", "language=aze", "-metadata:s:s:0", "language=aze", "-metadata:s:s:0", "title=Azərbaycanca",
                    "-metadata:s:s:1", "language=rus", "-metadata:s:s:1", "title=Русский",
                    "-metadata:s:s:2", "language=eng", "-metadata:s:s:2", "title=English",
                    "-disposition:s:0", "default", "-movflags", "+faststart", "-shortest", final], check=True)
    os.remove(silent)
    print(f"done: {final}  {total:.1f}s  {os.path.getsize(final)/1e6:.1f} MB")

if __name__ == "__main__":
    main()
