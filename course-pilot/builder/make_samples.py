#!/usr/bin/env python3
"""Make ~20-second samples of Microsoft's two Azerbaijani voices from the lesson's opening (segments s01 + s02).

  python -m pip install edge-tts
  python make_samples.py          # writes samples/sample-banu.mp3 and samples/sample-babek.mp3
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from segments import SEGMENTS
from pronunciation import expand
text = " ".join(expand(s["say"]) for s in SEGMENTS[:2])
out = os.path.join(HERE, "samples"); os.makedirs(out, exist_ok=True)
for name, voice in [("banu", "az-AZ-BanuNeural"), ("babek", "az-AZ-BabekNeural")]:
    path = os.path.join(out, f"sample-{name}.mp3")
    subprocess.run([sys.executable, "-m", "edge_tts", "--voice", voice, "--rate", "-5%",
                    "--text", text, "--write-media", path], check=True)
    print("wrote", path)
