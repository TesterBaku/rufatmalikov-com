#!/usr/bin/env python3
"""Build narrated lesson videos for the rufatmalikov.com courses.

  python build.py --list                       # list the lessons
  python build.py python-sdet-m01              # build one lesson (voice + video + subtitles + YouTube text)
  python build.py --all                        # build every lesson, one after the other
  python build.py --all --skip-built           # ... but skip lessons whose video is already up to date
  python build.py --check --all                # no voice, no video: validate scripts, render preview frames,
                                               # write each lesson's script.md (works offline)

Every lesson lives in lessons/<lesson-id>/:
  lesson.py      META (course, module, page URL, ...) and SEGMENTS (one voice clip each)
  code/          files shown in "code" scenes
  outputs/       real terminal output for "term" scenes (first line = the command that was run)
  images/        real screenshots for "image" scenes
  youtube.md     YouTube title, description and tags ({{CHAPTERS}} is filled in from the real timings)
  voice/own/     optional: your own recording of a segment (s05.wav / .mp3 / .m4a) wins over the synthetic voice

Output goes to <out>/<lesson-id>/ (default: ./out): <lesson-id>.mp4, <lesson-id>.az/.ru/.en.srt,
youtube.txt (ready to paste), segments.json (timings), and clips/ (cached voice clips; a rerun only
re-voices segments whose text changed).
"""
import argparse, importlib.util, json, os, re, subprocess, sys, time, wave, shutil
from PIL import Image, ImageDraw, ImageFont
from pygments.lexers import get_lexer_for_filename, TextLexer, DockerLexer
from pygments.util import ClassNotFound
from pygments.token import Token

HERE = os.path.dirname(os.path.abspath(__file__))
LESSONS = os.path.join(HERE, "lessons")
sys.path.insert(0, HERE)
import pronunciation

W, H, FPS = 1920, 1080, 25
CHARS_PER_SEC = 13.0   # Babek at --rate=-5%, roughly; only used for --check estimates

# ---------- lessons ----------
def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod

class Lesson:
    def __init__(self, lid):
        self.id = lid
        self.dir = os.path.join(LESSONS, lid)
        path = os.path.join(self.dir, "lesson.py")
        if not os.path.exists(path):
            raise SystemExit(f"No lesson '{lid}'. Run: python build.py --list")
        mod = _load(path, "lesson_" + lid.replace("-", "_"))
        self.meta, self.segments = mod.META, mod.SEGMENTS
        self.extra_terms = {}
        tp = os.path.join(self.dir, "terms.py")   # lesson-local respellings, to be merged into pronunciation.py
        if os.path.exists(tp):
            self.extra_terms = _load(tp, "terms_" + lid.replace("-", "_")).TERMS
        self.header = f"{self.meta['course']}  ·  {self.meta['module']}"

    def say(self, seg):
        return pronunciation.expand(seg["say"], self.extra_terms)

    def path(self, *p):
        return os.path.join(self.dir, *p)

def all_lessons():
    return sorted(d for d in os.listdir(LESSONS) if os.path.exists(os.path.join(LESSONS, d, "lesson.py")))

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
       Token.Keyword.Constant: (121, 192, 255), Token.Name.Tag: (126, 231, 135), Token.Name.Attribute: (121, 192, 255),
       Token.Name.Other: (210, 168, 255), Token.Keyword.Type: (255, 166, 87)}
def tokcolor(t):
    while t is not None:
        if t in TOK: return TOK[t]
        t = t.parent
    return FG

F = dict(course=font(SANS, 26), section=font(SANS_B, 40), title=font(SANS_B, 92), sub=font(SANS, 44),
         head=font(SANS_B, 60), bullet=font(SANS, 44), note=font(SANS_B, 34), win=font(SANS, 24),
         code=font(MONO, 31), term=font(MONO, 27), cell=font(MONO_B, 40), cell2=font(SANS, 40), cell2b=font(SANS_B, 40),
         cellm=font(MONO, 38))

# ---------- voice ----------
def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()

def to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "22050", dst], check=True)

# edge-tts over IPv4 only: on some networks the voice service resets IPv6 connections during the TLS
# handshake, and aiohttp tries the IPv6 addresses first. Same command line as `python -m edge_tts`.
EDGE_TTS_IPV4 = """import socket, aiohttp.connector as c
_init = c.TCPConnector.__init__
def init(self, *a, **k):
    k["family"] = socket.AF_INET
    _init(self, *a, **k)
c.TCPConnector.__init__ = init
from edge_tts.util import main
main()
"""

def run_edge_tts(cmd, tries=5):
    """Run edge-tts, retrying with backoff: Microsoft's voice service sometimes drops the connection."""
    for n in range(1, tries + 1):
        r = subprocess.run(cmd)
        if r.returncode == 0:
            return
        if n == tries:
            raise SystemExit(f"edge-tts failed {tries} times in a row; check the internet connection and run again")
        wait = 2 ** n
        print(f"edge-tts failed (try {n} of {tries}), retrying in {wait} s ...", flush=True)
        time.sleep(wait)

def make_voice(L, engine, edge_voice, outdir):
    own = L.path("voice", "own")
    syn = os.path.join(outdir, "clips", "piper" if engine == "piper" else edge_voice)
    act = os.path.join(outdir, "clips", "_active")
    os.makedirs(syn, exist_ok=True); os.makedirs(act, exist_ok=True)
    piper_voice = None
    clips = []
    for s in L.segments:
        mine = [os.path.join(own, s["id"] + e) for e in (".wav", ".mp3", ".m4a")]
        mine = [m for m in mine if os.path.exists(m)]
        out = os.path.join(act, s["id"] + ".wav")
        if mine:
            to_wav(mine[0], out); src = "own"
        else:
            sp = os.path.join(syn, s["id"] + ".wav")
            say = L.say(s)
            # each clip keeps the text it was made from beside it; a changed text or respelling remakes the clip
            said = sp[:-4] + ".txt"
            stale = os.path.exists(sp) and (not os.path.exists(said) or open(said, encoding="utf-8").read() != say)
            if stale or not os.path.exists(sp):
                print(f"  voice {s['id']}", flush=True)
                if engine == "edge":
                    mp3 = sp[:-4] + ".mp3"
                    run_edge_tts([sys.executable, "-c", EDGE_TTS_IPV4, "--voice", edge_voice, "--rate=-5%", "--text", say,
                                  "--write-media", mp3])
                    tmp = sp + ".tmp.wav"; to_wav(mp3, tmp); os.remove(mp3)
                    # 0.15 s lead and 0.45 s tail so scenes breathe between sentences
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

def estimate_durations(L):
    return [max(2.5, len(L.say(s)) / CHARS_PER_SEC + 0.6) for s in L.segments]

# ---------- text helpers ----------
def tw(d, txt, f): return d.textlength(txt, font=f)
def rr(d, box, r, fill, outline=None):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=2 if outline else 0)

# ---------- scene drawing ----------
PX0, PY0, PX1, PY1 = 90, 140, 1830, 840
LH_CODE, LH_TERM = 44, 35
CODE_X0 = PX0 + 110
_m = ImageDraw.Draw(Image.new("RGB", (10, 10)))
# Fixed line widths, so a script that passes --check on one computer passes on every other one.
# Pillow measures the same font differently with and without its "raqm" text engine (Windows usually
# has none: 19 px per character instead of 18.66), so the code cell width is capped to fit 86 characters.
CODE_MAXCH, TERM_MAXCH = 86, 103
CODE_CW = min(tw(_m, "M", F["code"]), (PX1 - 24 - CODE_X0) / CODE_MAXCH)
TERM_CW = tw(_m, "M", F["term"])
CODE_VIS = int((PY1 - PY0 - 52 - 40) / LH_CODE)
TERM_VIS = int((PY1 - PY0 - 52 - 34) / LH_TERM)

def chrome(img, d, header, section):
    d.text((90, 38), header, font=F["course"], fill=DIM)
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
    mix = lambda c: tuple(int(BG[i] + (c[i] - BG[i]) * alpha) for i in range(3))
    rr(d, (x0, y0, x0 + w_, y0 + 72), 36, mix((31, 58, 96)), None)
    d.ellipse((x0 + 26, y0 + 28, x0 + 42, y0 + 44), fill=mix(YELLOW))
    d.text((x0 + 58, y0 + 15), text, font=f, fill=mix(FG))

def lexer_for(fname):
    base = os.path.basename(fname)
    if base.lower().startswith("dockerfile"): return DockerLexer()
    try:
        return get_lexer_for_filename(base)
    except ClassNotFound:
        return TextLexer()

def code_tokens(src, fname):
    out = []  # list of (char, colour)
    for ttype, val in lexer_for(fname).get_tokens(src):
        c = tokcolor(ttype)
        out += [(ch, c) for ch in val]
    if out and out[-1][0] == "\n" and not src.endswith("\n"): out.pop()
    return out

def draw_code(img, d, src, fname, shown, focus=None, cursor=True, t=0.0):
    toks = code_tokens(src, fname)
    shown = min(shown, len(toks))
    lines = [[]]
    for ch, c in toks[:shown]:
        if ch == "\n": lines.append([])
        else: lines[-1].append((ch, c))
    total_lines = src.count("\n") + 1
    vis = CODE_VIS
    cur_line = len(lines) - 1
    all_lines = src.split("\n")
    focus_idx = None
    if focus:
        for i, l in enumerate(all_lines):
            if focus in l: focus_idx = i; break
    anchor = focus_idx if focus_idx is not None else cur_line
    top = max(0, min(anchor - vis + 3, total_lines - vis)) if total_lines > vis else 0
    if focus_idx is not None and total_lines > vis: top = max(0, min(focus_idx - vis // 2, total_lines - vis))
    cw = CODE_CW
    x0, y0 = CODE_X0, PY0 + 52 + 24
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
        for ch, c in lines[li][:CODE_MAXCH]:
            d.text((x, y), ch, font=F["code"], fill=c); x += cw
        if cursor and li == cur_line and int(t * 2) % 2 == 0:
            d.rectangle((x + 2, y + 2, x + cw * 0.55, y + 36), fill=ACCENT)
    if total_lines > vis:  # scroll hint
        h = (PY1 - PY0 - 70) * vis / total_lines; yy = PY0 + 60 + (PY1 - PY0 - 70) * top / total_lines
        d.rounded_rectangle((PX1 - 14, yy, PX1 - 8, yy + h), 3, fill=BORDER)
    return d

def term_color(line):
    if re.search(r"✘|×|\bFAILED\b|\b\d+ failed\b|^E\s|AssertionError|^>|!!!|Error:", line): return RED
    if re.search(r"✓|\bPASSED\b|\b\d+ passed\b", line): return GREEN
    if re.search(r"\bSKIPPED\b|\bskipped\b|\bflaky\b|\bXFAIL\b|\bxfail", line): return YELLOW
    if line.startswith("=") or line.startswith("_"): return DIM
    return FG

def clip_line(txt, n):
    return txt if len(txt) <= n else txt[:n - 1] + "…"

def draw_term(img, d, prompt, cmd, out_lines, cmd_chars, n_lines, focus=None, t=0.0):
    x0, y0 = PX0 + 34, PY0 + 52 + 22
    vis = TERM_VIS
    rows = [("prompt", cmd[:cmd_chars])] + [("out", l) for l in out_lines[:n_lines]]
    top = max(0, len(rows) - vis)
    if focus and n_lines >= len(out_lines):
        fi = next((i + 1 for i, l in enumerate(out_lines) if focus in l), None)
        if fi is not None and (fi >= top + vis or fi < top): top = max(0, min(fi - vis // 2, len(rows) - vis))
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i, (kind, txt) in enumerate(rows[top:top + vis]):
        y = y0 + i * LH_TERM
        if kind == "out" and focus and focus in txt and n_lines >= len(out_lines):
            od.rectangle((PX0 + 4, y - 3, PX1 - 4, y + LH_TERM - 3), fill=(227, 179, 65, 55))
    img.alpha_composite(ov); d = ImageDraw.Draw(img)
    for i, (kind, txt) in enumerate(rows[top:top + vis]):
        y = y0 + i * LH_TERM
        if kind == "prompt":
            d.text((x0, y), prompt, font=F["term"], fill=GREEN)
            xx = x0 + tw(d, prompt, F["term"])
            txt = clip_line(txt, TERM_MAXCH - len(prompt))
            d.text((xx, y), txt, font=F["term"], fill=FG)
            if cmd_chars < len(cmd) or n_lines == 0:
                if int(t * 2) % 2 == 0:
                    cx = xx + tw(d, txt, F["term"]); d.rectangle((cx + 2, y + 2, cx + 13, y + 26), fill=FG)
        else:
            d.text((x0, y), clip_line(txt, TERM_MAXCH), font=F["term"], fill=term_color(txt))
    return d

# "run" scenes: the in-browser playground of the beginner Python course (code, Run button, output),
# drawn like the lesson page's own runner, because that course runs in the browser and installs nothing.
RUN_BTN = (176, 58, 20); RUN_BTN_DOWN = (130, 40, 12)
RUN_OUT_VIS = 6

def run_layout(ncode):
    ed0 = PY0 + 52 + 22
    ed1 = ed0 + max(3, ncode) * LH_CODE + 18
    by0 = ed1 + 26
    oy0 = by0 + 64 + 58
    return ed0, ed1, by0, oy0

def run_color(line):
    return RED if line.startswith("● ") else term_color(line)

def draw_run(img, d, src, fname, out_lines, shown, n_out, pressed, ran, focus=None, cursor=True, t=0.0, inputs=None):
    toks = code_tokens(src, fname)
    shown = min(shown, len(toks))
    lines = [[]]
    for ch, c in toks[:shown]:
        if ch == "\n": lines.append([])
        else: lines[-1].append((ch, c))
    all_lines = src.split("\n")
    ed0, ed1, by0, oy0 = run_layout(len(all_lines))
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    fcode = next((i for i, l in enumerate(all_lines) if focus and focus in l), None)
    fout = next((i for i, l in enumerate(out_lines) if focus and focus in l), None) if fcode is None else None
    if fcode is not None:
        y = ed0 + fcode * LH_CODE; od.rectangle((PX0 + 2, y - 4, PX1 - 2, y + LH_CODE - 6), fill=FOCUS)
    img.alpha_composite(ov); d = ImageDraw.Draw(img)
    cur_line = len(lines) - 1
    for li, ln in enumerate(lines):
        y = ed0 + li * LH_CODE
        d.text((PX0 + 30, y), f"{li + 1:>3}", font=F["code"], fill=(72, 79, 88))
        x = CODE_X0
        for ch, c in ln[:CODE_MAXCH]:
            d.text((x, y), ch, font=F["code"], fill=c); x += CODE_CW
        if cursor and li == cur_line and int(t * 2) % 2 == 0:
            d.rectangle((x + 2, y + 2, x + CODE_CW * 0.55, y + 36), fill=ACCENT)
    d.line((PX0 + 2, ed1, PX1 - 2, ed1), fill=BORDER, width=2)
    # the Run button, as on the lesson page: a triangle and "İşə sal"
    bx0 = PX0 + 34; label = "İşə sal"; bw = 70 + tw(d, label, F["note"]) + 34
    rr(d, (bx0, by0, bx0 + bw, by0 + 64), 12, RUN_BTN_DOWN if pressed else RUN_BTN)
    d.polygon([(bx0 + 30, by0 + 18), (bx0 + 30, by0 + 46), (bx0 + 54, by0 + 32)], fill=FG)
    d.text((bx0 + 70, by0 + 13), label, font=F["note"], fill=FG)
    if ran: d.text((bx0 + bw + 28, by0 + 17), "Hazırdır", font=F["win"], fill=GREEN)
    if inputs:   # the page's "Daxiletmələr (input() üçün)" box, one value per line; shown here on one row
        lab = "Daxiletmələr:"; ix = PX1 - 34 - tw(d, lab, F["win"]) - 20 - tw(d, "  ·  ".join(inputs), F["term"]) - 28
        d.text((ix, by0 + 17), lab, font=F["win"], fill=DIM)
        jx = ix + tw(d, lab, F["win"]) + 20
        rr(d, (jx - 14, by0 + 8, PX1 - 34, by0 + 56), 8, BG, BORDER)
        d.text((jx, by0 + 15), "  ·  ".join(inputs), font=F["term"], fill=YELLOW)
    d.line((PX0 + 2, by0 + 64 + 24, PX1 - 2, by0 + 64 + 24), fill=BORDER, width=2)
    d.text((PX0 + 34, by0 + 64 + 30), "NƏTİCƏ", font=F["win"], fill=DIM)
    rr(d, (PX0 + 22, oy0, PX1 - 22, PY1 - 22), 10, BG, BORDER)
    if fout is not None and n_out > fout and fout < RUN_OUT_VIS:   # highlight drawn over the panel, under the text
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); y = oy0 + 18 + fout * LH_TERM
        ImageDraw.Draw(ov).rectangle((PX0 + 24, y - 3, PX1 - 24, y + LH_TERM - 3), fill=(227, 179, 65, 55))
        img.alpha_composite(ov); d = ImageDraw.Draw(img)
    for i, l in enumerate(out_lines[:min(n_out, RUN_OUT_VIS)]):
        d.text((PX0 + 46, oy0 + 18 + i * LH_TERM), clip_line(l, TERM_MAXCH - 2), font=F["term"], fill=run_color(l))
    return d

def ease(x): return 0 if x <= 0 else 1 if x >= 1 else 1 - (1 - x) ** 3

def read_output(L, name):
    lines = open(L.path("outputs", name + ".txt"), encoding="utf-8").read().rstrip("\n").split("\n")
    return lines[0], lines[1:]

class Scene:
    def __init__(self, L, seg, dur):
        self.L = L; self.s = seg["scene"]; self.dur = dur; self.seg = seg
        typ = self.s["type"]
        if typ == "code":
            self.src = open(L.path("code", self.s["file"]), encoding="utf-8").read().rstrip("\n")
            self.nchars = len(code_tokens(self.src, self.s["file"]))
        elif typ == "term":
            self.cmd, self.out = read_output(L, self.s["out"])
        elif typ == "run":
            self.src = open(L.path("code", self.s["file"]), encoding="utf-8").read().rstrip("\n")
            self.nchars = len(code_tokens(self.src, self.s["file"]))
            self.out = open(L.path("outputs", self.s["out"] + ".txt"), encoding="utf-8").read().rstrip("\n").split("\n")
        elif typ == "image":
            self.pic = Image.open(L.path("images", self.s["file"])).convert("RGB")

    def frame(self, t):
        img = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(img)
        s = self.s; typ = s["type"]
        chrome(img, d, self.L.header, s.get("section", ""))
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
            window(d, s["file"] + "  —  " + self.L.meta["project"])
            if s.get("hold"):
                d = draw_code(img, d, self.src, s["file"], self.nchars, focus=s.get("focus"), cursor=False, t=t)
            else:
                type_end = max(1.5, self.dur * 0.78)
                shown = int(self.nchars * min(1, max(0, (t - 0.3) / type_end)))
                d = draw_code(img, d, self.src, s["file"], shown, cursor=True, t=t)
        elif typ == "term":
            window(d, "Terminal  —  " + self.L.meta["project"])
            ct = min(1.4, 0.05 * len(self.cmd))
            cmd_chars = int(len(self.cmd) * min(1, max(0, (t - 0.3) / ct)))
            n = 0 if t < 0.3 + ct + 0.25 else int(len(self.out) * min(1, (t - 0.55 - ct) / 0.7)) + 1
            d = draw_term(img, d, self.L.meta["prompt"], self.cmd, self.out, cmd_chars, min(n, len(self.out)),
                          focus=s.get("focus"), t=t)
        elif typ == "run":
            window(d, "Kod meydançası  —  " + self.L.meta["project"])
            if s.get("hold"):   # already run: code and output in place
                d = draw_run(img, d, self.src, s["file"], self.out, self.nchars, len(self.out), False, True,
                             focus=s.get("focus"), cursor=False, t=t, inputs=s.get("inputs"))
            elif s.get("ready"):  # code already in the editor (as on the page): press Run, then the output appears
                shown, tp = self.nchars, max(1.2, self.dur * 0.55)
            else:               # type the code, press Run, then the output appears
                type_end = max(1.2, self.dur * 0.5)
                shown = int(self.nchars * min(1, max(0, (t - 0.3) / type_end)))
                tp = 0.3 + type_end + 0.3
            if not s.get("hold"):
                n = 0 if t < tp + 0.35 else int(len(self.out) * min(1, (t - tp - 0.35) / 0.5)) + 1
                d = draw_run(img, d, self.src, s["file"], self.out, shown, min(n, len(self.out)),
                             tp <= t < tp + 0.25, t >= tp + 0.35, focus=s.get("focus"), cursor=t < tp, t=t,
                             inputs=s.get("inputs"))
        elif typ == "image":
            window(d, s.get("url") or s["file"])
            bx0, by0, bx1, by1 = PX0 + 2, PY0 + 52, PX1 - 2, PY1 - 2
            pw, ph = self.pic.size
            sc = min((bx1 - bx0) / pw, (by1 - by0) / ph)
            zoom = 1 + 0.03 * ease(t / max(1, self.dur))   # slow push-in keeps a still picture alive
            nw, nh = int(pw * sc * zoom), int(ph * sc * zoom)
            pic = self.pic.resize((nw, nh), Image.LANCZOS)
            cw_, ch_ = min(nw, bx1 - bx0), min(nh, by1 - by0)
            ox, oy = (nw - cw_) // 2, (nh - ch_) // 2
            pic = pic.crop((ox, oy, ox + cw_, oy + ch_))
            px, py = bx0 + ((bx1 - bx0) - cw_) // 2, by0 + ((by1 - by0) - ch_) // 2
            img.paste(pic, (px, py))
            d = ImageDraw.Draw(img)
            if s.get("box") and t > 0.6:   # highlight a region, given in the screenshot's own pixels
                x0, y0, x1, y1 = s["box"]; k = sc * zoom
                m = lambda x, y: (px + x * k - ox, py + y * k - oy)
                a0, a1 = m(x0, y0), m(x1, y1)
                d.rounded_rectangle((a0[0] - 6, a0[1] - 6, a1[0] + 6, a1[1] + 6), 10, outline=YELLOW, width=5)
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

def write_srt(L, lang, timeline, path):
    cues = []
    for seg, (st, dur) in zip(L.segments, timeline):
        lead, tail = 0.15, 0.4
        parts = split_sentences(seg[lang]); total = sum(len(p) for p in parts)
        t = st + lead; span = max(0.5, dur - lead - tail)
        for p in parts:
            d_ = span * len(p) / total
            cues.append((t, t + d_, wrap2(p))); t += d_
    with open(path, "w", encoding="utf-8") as f:
        for i, (a, b, txt) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")

# ---------- chapters & YouTube text ----------
def chapters(L, timeline):
    """YouTube chapters from each scene's `chapter` (or else its `section`); the first is 0:00 Giriş.
    A segment with neither continues the chapter before it. Chapters under 10 s are folded into the
    one before, as YouTube requires; fewer than 3 chapters means none."""
    raw, cur = [], None
    for i, (seg, (st, _)) in enumerate(zip(L.segments, timeline)):
        sc = seg["scene"]
        name = sc.get("chapter") or ("Giriş" if i == 0 else sc.get("section") or cur)
        if name != cur:
            raw.append([st, name]); cur = name
    total = timeline[-1][0] + timeline[-1][1]
    out = []
    for st, name in raw:
        if out and st - out[-1][0] < 10: continue      # previous chapter would be under 10 s
        out.append([st, name])
    if len(out) > 1 and total - out[-1][0] < 10: out.pop()
    out[0][0] = 0.0
    return out if len(out) >= 3 else []

def mmss(x):
    x = int(x); return f"{x // 60}:{x % 60:02}"

def youtube_text(L, timeline, estimated=False):
    src = L.path("youtube.md")
    if not os.path.exists(src): return None
    txt = open(src, encoding="utf-8").read()
    ch = chapters(L, timeline)
    block = "\n".join(f"{mmss(st)} {name}" for st, name in ch)
    if estimated and block:
        block = "(estimated timings; the real build replaces these)\n" + block
    return txt.replace("{{CHAPTERS}}", block)

def parse_youtube(txt):
    parts, cur = {}, None
    for line in txt.split("\n"):
        m = re.match(r"^# (Title|Description|Tags)\s*$", line)
        if m: cur = m.group(1); parts[cur] = []; continue
        if cur: parts[cur].append(line)
    return {k: "\n".join(v).strip() for k, v in parts.items()}

# ---------- check / preview ----------
def check_lesson(L, outdir, render=True):
    """Validate a lesson without voice; render a preview frame per segment; write script.md."""
    problems, warns = [], []
    d = _m
    ids = [s["id"] for s in L.segments]
    if len(set(ids)) != len(ids): problems.append("duplicate segment ids")
    for k in ("course", "module", "page", "project", "prompt"):
        if k not in L.meta: problems.append(f"META is missing '{k}'")
    if d.textlength(L.header, font=F["course"]) > W - 2 * 90 - 260: problems.append("header (course + module) too long")
    for s in L.segments:
        sid, sc = s["id"], s.get("scene", {})
        for k in ("az", "say", "ru", "en", "scene"):
            if not s.get(k): problems.append(f"{sid}: missing '{k}'")
        try: L.say(s)
        except KeyError as e: problems.append(f"{sid}: {e.args[0]}")
        typ = sc.get("type")
        if typ not in ("title", "note", "table", "code", "term", "run", "image"):
            problems.append(f"{sid}: unknown scene type {typ!r}"); continue
        if sc.get("section") and d.textlength(sc["section"], font=F["section"]) > PX1 - PX0:
            problems.append(f"{sid}: section text too wide")
        if sc.get("note") and d.textlength(sc["note"], font=F["note"]) + 90 > W - 160:
            problems.append(f"{sid}: note pill too wide")
        if typ == "title":
            for k in ("title", "sub"):
                if d.textlength(sc.get(k, ""), font=F[k]) > W - 180: problems.append(f"{sid}: title-card {k} too wide")
        elif typ in ("note", "table"):
            items = sc.get("bullets") or sc.get("rows") or []
            if not items: problems.append(f"{sid}: no bullets/rows")
            if len(items) > 6: problems.append(f"{sid}: more than 6 bullets/rows")
            if d.textlength(sc.get("heading", ""), font=F["head"]) > PX1 - PX0 - 140: problems.append(f"{sid}: heading too wide")
            for it in items:
                if typ == "note" and d.textlength(it, font=F["bullet"]) > PX1 - PX0 - 160:
                    problems.append(f"{sid}: bullet too wide: {it!r}")
                if typ == "table":
                    mc = sc.get("mono_col", 0)
                    if d.textlength(it[0], font=F["cell"] if mc == 0 else F["cell2b"]) > 520:
                        problems.append(f"{sid}: table cell too wide: {it[0]!r}")
                    if d.textlength(it[1], font=F["cell2"] if mc == 0 else F["cellm"]) > PX1 - 70 - (PX0 + 620):
                        problems.append(f"{sid}: table cell too wide: {it[1]!r}")
        elif typ == "code":
            p = L.path("code", sc.get("file", ""))
            if not os.path.isfile(p): problems.append(f"{sid}: code file missing: {sc.get('file')}"); continue
            src = open(p, encoding="utf-8").read().rstrip("\n").split("\n")
            if any(len(l) > CODE_MAXCH for l in src):
                problems.append(f"{sid}: {sc['file']} has lines over {CODE_MAXCH} chars (cut off on screen)")
            if len(src) > CODE_VIS and not sc.get("hold"):
                warns.append(f"{sid}: {sc['file']} has {len(src)} lines; only {CODE_VIS} fit, it scrolls while typing")
            if sc.get("focus") and not any(sc["focus"] in l for l in src):
                problems.append(f"{sid}: focus text not found in {sc['file']}")
        elif typ == "term":
            p = L.path("outputs", sc.get("out", "") + ".txt")
            if not os.path.isfile(p): problems.append(f"{sid}: output missing: {sc.get('out')}"); continue
            cmd, out = read_output(L, sc["out"])
            if len(L.meta.get("prompt", "")) + len(cmd) > TERM_MAXCH: warns.append(f"{sid}: command is cut off on screen")
            if any(len(l) > TERM_MAXCH for l in out):
                warns.append(f"{sid}: output '{sc['out']}' has lines over {TERM_MAXCH} chars (shown cut with …)")
            if sc.get("focus") and not any(sc["focus"] in l for l in out):
                problems.append(f"{sid}: focus text not found in output {sc['out']}")
        elif typ == "run":
            p = L.path("code", sc.get("file", "")); po = L.path("outputs", sc.get("out", "") + ".txt")
            if not os.path.isfile(p): problems.append(f"{sid}: code file missing: {sc.get('file')}"); continue
            if not os.path.isfile(po): problems.append(f"{sid}: output missing: {sc.get('out')}"); continue
            src = open(p, encoding="utf-8").read().rstrip("\n").split("\n")
            out = open(po, encoding="utf-8").read().rstrip("\n").split("\n")
            if any(len(l) > CODE_MAXCH for l in src): problems.append(f"{sid}: {sc['file']} has lines over {CODE_MAXCH} chars")
            if run_layout(len(src))[3] + 18 + min(len(out), RUN_OUT_VIS) * LH_TERM > PY1 - 22:
                problems.append(f"{sid}: code and output too tall for one run scene")
            if len(out) > RUN_OUT_VIS: warns.append(f"{sid}: output has {len(out)} lines; only {RUN_OUT_VIS} fit")
            if any(len(l) > TERM_MAXCH - 2 for l in out): warns.append(f"{sid}: output lines cut off with …")
            if sc.get("focus") and not any(sc["focus"] in l for l in src + out):
                problems.append(f"{sid}: focus text not found in code or output")
            ins = sc.get("inputs", [])
            if not isinstance(ins, list) or not all(isinstance(v, str) for v in ins):
                problems.append(f"{sid}: inputs must be a list of strings")
            elif ins and _m.textlength("   ".join(ins), font=F["term"]) > 800:
                problems.append(f"{sid}: inputs too long to show")
            for ch in set("".join(src + out)):
                if ord(ch) > 0xFFFF: problems.append(f"{sid}: {ch!r} can't be drawn by the code font; leave it out")
        elif typ == "image":
            if not os.path.isfile(L.path("images", sc.get("file", ""))): problems.append(f"{sid}: image missing: {sc.get('file')}")
    yt = L.path("youtube.md")
    if not os.path.exists(yt): problems.append("youtube.md missing")
    else:
        y = parse_youtube(open(yt, encoding="utf-8").read())
        for k in ("Title", "Description", "Tags"):
            if not y.get(k): problems.append(f"youtube.md: '# {k}' section missing or empty")
        if len(y.get("Title", "")) > 100: problems.append("youtube.md: title over 100 characters")
        if "<" in y.get("Description", "") or ">" in y.get("Description", ""):
            problems.append("youtube.md: YouTube does not allow < or > in descriptions")
        if "{{CHAPTERS}}" not in y.get("Description", ""): problems.append("youtube.md: no {{CHAPTERS}} line")
        if len(y.get("Description", "")) > 4600: problems.append("youtube.md: description too long (YouTube max 5000 with chapters)")
        if len(y.get("Tags", "")) > 450: problems.append("youtube.md: tags over 450 characters")
    if problems:
        return problems, warns, 0.0
    durs = estimate_durations(L)
    timeline, t = [], 0.0
    for du in durs: timeline.append((t, du)); t += du
    write_script_md(L, timeline, estimated=True)
    os.makedirs(outdir, exist_ok=True)
    ytxt = youtube_text(L, timeline, estimated=True)
    if ytxt: open(os.path.join(outdir, "youtube.txt"), "w", encoding="utf-8").write(ytxt)
    if render:
        pdir = os.path.join(outdir, "preview"); os.makedirs(pdir, exist_ok=True)
        thumbs = []
        for s, (st, du) in zip(L.segments, timeline):
            fr = Scene(L, s, du).frame(du - 0.05)
            fr.save(os.path.join(pdir, s["id"] + ".png"))
            thumbs.append(fr.resize((480, 270)))
        cols = 4; rows = (len(thumbs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 480, rows * 270), BG)
        for i, th in enumerate(thumbs): sheet.paste(th, ((i % cols) * 480, (i // cols) * 270))
        sheet.save(os.path.join(outdir, "preview.png"))
    return problems, warns, t

def write_script_md(L, timeline, estimated=False):
    total = timeline[-1][0] + timeline[-1][1]
    lines = [f"# {L.meta['course']}, {L.meta['module']}", "",
             f"Lesson page: {L.meta['page']}", "",
             "Narration in Azerbaijani, one segment = one voice clip. `Say` is what the voice reads "
             "(English terms respelled from pronunciation.py). To record your own voice, read the **AZ** line "
             "and save it as `voice/own/<id>.wav` in this folder.", "",
             f"Length: about {mmss(total)} (estimated before voicing)" if estimated else f"Length: {mmss(total)}", ""]
    for s, (st, du) in zip(L.segments, timeline):
        sc = s["scene"]; typ = sc["type"]
        screen = {"title": f"Title card: {sc.get('title')}", "note": f"Bullet list: {sc.get('heading')}",
                  "table": f"Table: {sc.get('heading')}",
                  "code": f"Code: {sc.get('file')}" + (" (held)" if sc.get("hold") else " (typed)"),
                  "term": f"Terminal: outputs/{sc.get('out')}.txt",
                  "run": f"Playground: {sc.get('file')} → outputs/{sc.get('out')}.txt" + (" (held)" if sc.get("hold") else " (run)" if sc.get("ready") else " (typed, run)"), "image": f"Screenshot: images/{sc.get('file')}"}[typ]
        lines += [f"## {s['id']}  (~{mmss(st)})", f"Screen: {screen}", "",
                  f"**AZ:** {s['az']}", "", f"Say: {L.say(s)}", "", f"RU: {s['ru']}", "", f"EN: {s['en']}", ""]
    open(L.path("script.md"), "w", encoding="utf-8").write("\n".join(lines))

# ---------- build ----------
def build(L, a):
    outdir = os.path.join(a.out, L.id); os.makedirs(outdir, exist_ok=True)
    problems, warns, _ = check_lesson(L, outdir, render=False)
    if problems:
        raise SystemExit(f"{L.id}: fix these first:\n  " + "\n  ".join(problems))
    print(f"== {L.id}: {L.meta['module']}", flush=True)
    clips = make_voice(L, a.voice, a.edge_voice, outdir)
    timeline, t = [], 0.0
    for c in clips: timeline.append((t, c["dur"])); t += c["dur"]
    total = t
    json.dump([dict(id=c["id"], start=round(st, 3), end=round(st + c["dur"], 3), voice=c["source"],
                    az=s["az"], say=L.say(s), ru=s["ru"], en=s["en"], scene=s["scene"])
               for c, (st, _), s in zip(clips, timeline, L.segments)],
              open(os.path.join(outdir, "segments.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    srts = {}
    for lang in ("az", "ru", "en"):
        srts[lang] = os.path.join(outdir, f"{L.id}.{lang}.srt"); write_srt(L, lang, timeline, srts[lang])
    ytxt = youtube_text(L, timeline)
    if ytxt: open(os.path.join(outdir, "youtube.txt"), "w", encoding="utf-8").write(ytxt)
    lst = os.path.join(outdir, "_concat.txt")
    with open(lst, "w", encoding="utf-8") as f:
        for c in clips: f.write("file '" + c["path"].replace("\\", "/") + "'\n")
    narr = os.path.join(outdir, "narration.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-ar", "44100", narr], check=True)
    os.remove(lst)
    if a.only_audio: return
    silent = os.path.join(outdir, "_video.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "24",
                           "-tune", "stillimage", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    nframes = int(round(total * FPS)); seg_i = 0; scenes = {}; prev_last = None; XF = 8
    for fi in range(nframes):
        tt = fi / FPS
        while seg_i + 1 < len(timeline) and tt >= timeline[seg_i + 1][0]:
            seg_i += 1
        st, dur = timeline[seg_i]
        if seg_i not in scenes:
            scenes = {seg_i: Scene(L, L.segments[seg_i], dur)}
        local = tt - st
        img = scenes[seg_i].frame(local)
        # crossfade at a scene change (not when the same code file just continues)
        prev = L.segments[seg_i - 1]["scene"] if seg_i else None
        cont = prev and prev.get("file") and prev.get("file") == L.segments[seg_i]["scene"].get("file")
        if seg_i and not cont and local < XF / FPS and prev_last is not None:
            img = Image.blend(prev_last, img, (local * FPS + 1) / (XF + 1))
        if seg_i + 1 < len(timeline) and tt + 1 / FPS >= timeline[seg_i + 1][0]:
            prev_last = img
        ff.stdin.write(img.tobytes())
        if fi % (FPS * 30) == 0: print(f"  frame {fi}/{nframes}", flush=True)
    ff.stdin.close(); ff.wait()
    final = os.path.join(outdir, f"{L.id}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", narr,
                    "-i", srts["az"], "-i", srts["ru"], "-i", srts["en"],
                    "-map", "0:v", "-map", "1:a", "-map", "2", "-map", "3", "-map", "4",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ac", "1", "-c:s", "mov_text",
                    "-metadata", f"title={L.meta['course']}: {L.meta['module']}",
                    "-metadata:s:a:0", "language=aze", "-metadata:s:s:0", "language=aze", "-metadata:s:s:0", "title=Azərbaycanca",
                    "-metadata:s:s:1", "language=rus", "-metadata:s:s:1", "title=Русский",
                    "-metadata:s:s:2", "language=eng", "-metadata:s:s:2", "title=English",
                    "-disposition:s:0", "default", "-movflags", "+faststart", "-shortest", final], check=True)
    os.remove(silent)
    print(f"done: {final}  {mmss(total)}  {os.path.getsize(final)/1e6:.1f} MB", flush=True)

def is_built(L, out):
    mp4 = os.path.join(out, L.id, f"{L.id}.mp4")
    if not os.path.exists(mp4): return False
    newest = max(os.path.getmtime(os.path.join(r, f)) for r, _, fs in os.walk(L.dir) for f in fs
                 if f != "script.md")
    newest = max(newest, os.path.getmtime(os.path.join(HERE, "pronunciation.py")))
    return os.path.getmtime(mp4) >= newest

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lessons", nargs="*", help="lesson ids, e.g. python-sdet-m01 playwright-m03")
    ap.add_argument("--all", action="store_true", help="every lesson")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--check", action="store_true", help="validate + preview frames + script.md; no voice or video")
    ap.add_argument("--skip-built", action="store_true", help="skip lessons whose video is up to date")
    ap.add_argument("--voice", choices=["piper", "edge"], default="edge")
    ap.add_argument("--edge-voice", default="az-AZ-BabekNeural")
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--only-audio", action="store_true")
    a = ap.parse_args()
    if a.list:
        for lid in all_lessons():
            L = Lesson(lid); print(f"{lid:18} {L.meta['course']}: {L.meta['module']}  ({len(L.segments)} segments)")
        return
    ids = all_lessons() if a.all else a.lessons
    if not ids: ap.error("name a lesson id, or use --all (see --list)")
    if a.check:
        bad = 0
        for lid in ids:
            L = Lesson(lid)
            problems, warns, total = check_lesson(L, os.path.join(a.out, lid))
            print(f"{'OK ' if not problems else 'FIX'} {lid:18} ~{mmss(total)}  {len(L.segments)} segments")
            for p in problems: print("     problem:", p)
            for w_ in warns: print("     warning:", w_)
            bad += bool(problems)
        sys.exit(1 if bad else 0)
    failed = []
    for lid in ids:
        L = Lesson(lid)
        if a.skip_built and is_built(L, a.out):
            print(f"skip {lid} (up to date)"); continue
        try:
            build(L, a)
        except (SystemExit, subprocess.CalledProcessError) as e:
            print(f"!! {lid} failed: {e}", flush=True); failed.append(lid)
            if len(ids) == 1: raise
    if failed:
        print("\nThese lessons failed; run them again on their own:", " ".join(failed)); sys.exit(1)

if __name__ == "__main__":
    main()
