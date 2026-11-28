#!/usr/bin/env python3
"""Make ~20-second samples of Microsoft's two Azerbaijani voices (Banu and Babek) from the opening of
Python for SDETs Modul 1 (segments s01 + s02), to compare voices.

  python -m pip install "edge-tts>=7.3.1" pillow numpy pygments
  python make_samples.py          # writes samples/sample-banu.mp3 and samples/sample-babek.mp3
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import Lesson, run_edge_tts
L = Lesson("python-sdet-m01")
text = " ".join(L.say(s) for s in L.segments[:2])
out = os.path.join(HERE, "samples"); os.makedirs(out, exist_ok=True)
for name, voice in [("banu", "az-AZ-BanuNeural"), ("babek", "az-AZ-BabekNeural")]:
    path = os.path.join(out, f"sample-{name}.mp3")
    run_edge_tts([sys.executable, "-m", "edge_tts", "--voice", voice, "--rate=-5%",
                  "--text", text, "--write-media", path])
    print("wrote", path)
