# Pilot lesson video: Python for SDETs, Modul 1 (pytest əsasları)

**Video:** `python-sdet-module-1-az.mp4` (3:51, 1920x1080, Azerbaijani narration).
Azerbaijani, Russian and English subtitles are built into the mp4 (switchable in VLC and most players)
and also sit beside it as `.srt` files for YouTube.

## What's in here

| File | What it is |
|---|---|
| `python-sdet-module-1-az.mp4` | The pilot video |
| `python-sdet-module-1.az.srt` / `.ru.srt` / `.en.srt` | Subtitles, timed to the narration |
| `script.md` | The narration script, segment by segment, with timings and what's on screen |
| `segments.json` | Same script as data (start/end time, text in AZ/RU/EN, scene) |
| `builder/voice/synthetic-piper/s01.wav … s23.wav` | The synthetic voice, one clip per segment |
| `builder/voice/own/` | Empty. Your own recordings go here |
| `voice-samples/` | The same sentence in three synthetic voices, to compare |
| `builder/` | Everything needed to rebuild the video |

## About the voice

No Azerbaijani neural voice could be downloaded in the cloud machine that built this (Microsoft's
az-AZ voices, Google's voice and Meta's MMS voices are all blocked from there). So the narration uses a
**Turkish neural voice (Piper "tr_TR-dfki-medium") reading Azerbaijani pronunciation** produced by
espeak-ng's Azerbaijani rules. Sounds Turkish lacks are mapped to the nearest Turkish one (for example
ə → æ, x → h), so it has a Turkish accent: "xoş" comes out closer to "hoş".

Two better options:
1. **Your own voice** (see below), segment by segment, whenever you have time.
2. **Microsoft's Azerbaijani voices** on any computer with normal internet (section below).
   This path is written but could not be tested from the cloud machine.

## Microsoft's Azerbaijani voices (run on a computer with normal internet)

Microsoft has two free Azerbaijani neural voices: **Banu** (az-AZ-BanuNeural, female) and
**Babek** (az-AZ-BabekNeural, male). They need no account or key. Needs Python 3.10+ and ffmpeg.

1. Install, from the `builder` folder:

   ```bash
   python -m pip install "edge-tts>=7.3.1" pillow numpy pygments
   ```

   Older edge-tts versions (7.2.8 and below) get a 403 error from Microsoft.

2. Make a ~20-second sample of each voice (the lesson's opening, segments s01 and s02):

   ```bash
   python make_samples.py
   ```

   This writes `samples/sample-banu.mp3` and `samples/sample-babek.mp3`. Listen and pick one.

3. Rebuild the whole video. Babek is the default voice:

   ```bash
   python build.py
   # Banu instead: python build.py --edge-voice az-AZ-BanuNeural
   # old offline Turkish voice: python build.py --voice piper
   ```

   Output: `out/lesson.mp4` plus the three `.srt` files, retimed to the new voice. The clips land in
   `voice/synthetic-edge-<voice>/`, one per segment, so a rerun only fetches what's missing or what changed
   (each clip keeps the text it was made from in a `.txt` beside it). Your own
   recordings in `voice/own/` still win over any synthetic clip.

## Swap in your own voice for a segment

1. Open `script.md` and find the segment, e.g. `s05`. Read the **AZ** line aloud (not the "Say" line).
2. Save the recording as `builder/voice/own/s05.wav` (`.mp3` and `.m4a` work too). Any length is fine:
   the video stretches or shrinks that scene to fit your clip, and the subtitles move with it.
3. Rebuild (below). Segments without your recording keep the synthetic voice, so you can do this a few
   at a time and mix.

Tips: record in a quiet room, leave about half a second of silence at the start and end.

You can also just send the recordings in the chat and have Claude rebuild the video in the cloud.

## Rebuild the video

Needs Python 3.10+, ffmpeg on the PATH and normal internet (for Microsoft's voice).

```bash
cd builder
python -m pip install "edge-tts>=7.3.1" pillow numpy pygments
python build.py            # Babek; output lands in builder/out/lesson.mp4 (+ .srt files)
```

The old offline Turkish voice (`python build.py --voice piper`) also needs `pip install piper-tts` and
the voice model files `tr_TR-dfki-medium.onnx` and `tr_TR-dfki-medium.onnx.json` in `builder/voices/`,
from the `vits-piper-tr_TR-dfki-medium` archive in the k2-fsa/sherpa-onnx GitHub release "tts-models".

## English terms (how the voice says them)

The Azerbaijani voice would read "Python" or "pytest" as Azerbaijani words. So in each segment's
`say` text an English term is written in braces, like `{Python}` or `{pytest}`, and
`builder/pronunciation.py` holds one respelling for each, in Azerbaijani letters, that makes the voice
say it the English way. Fix a respelling there once and every lesson picks it up. Suffixes go right
after the braces: `{pytest}in`, `{float}ları`. A term with no entry stops the build with its name.
Azerbaijani "c" is the English "j" sound and "ç" is "ch". Symbols stay in Azerbaijani: `_` is "alt xətt", `-` is "tire", `==` is "bərabərdir".

| Term | Respelling |
|---|---|
| Python | Paytan |
| pytest | Paytest |
| Playwright | Pleyrayt |
| requests | rikvests |
| conftest | konftest |
| venv | vi env |
| JSON | Ceysən |
| API | ey pi ay |
| SDET / SDETs | Es-Di-İ-Ti / Es-Di-İ-Tiz |
| GitHub | Githab |
| CI | si ay |
| assert | əsört |
| assertion failed | əsörşın feyld |
| PASSED / FAILED | pəst / feyld |
| raises | reyziz |
| approx | əproks |
| as | əz |
| exc_info | eks info |
| fixture | fiksçər |
| parametrize | pərəmətrayz |
| float | flout |
| debug | dibaq |
| params | pərəmz |
| category | ketəqori |
| electronics | ilektroniks |
| product | prodəkt |
| status code | steytəs koud |
| -v / -q / -x / -k | tire vi / tire kyu / tire eks / tire key |

Listen to a rebuilt clip and change any respelling that still sounds off; delete nothing, the clip
remakes itself on the next build.

## Changing the content

- Narration and subtitles: edit `builder/segments.py` (`az` = subtitle and what you'd read,
  `say` = what the synthetic voice reads, with English terms in braces as above, `ru`/`en` =
  subtitle translations).
- Code on screen: `builder/lesson/tests/*.py` (same files as the lesson page).
- Terminal output on screen: `builder/outputs/*.txt`. These are real outputs, captured by running the
  lesson's tests with pytest 9.2.0 in a fresh venv against a running TestMarket Lab.
