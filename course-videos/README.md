# Course lesson videos

Narrated videos for every lesson of the two free courses on rufatmalikov.com, Azerbaijani first:

- **Python for SDETs**, Modules 0 to 12 (`python-sdet-m00` … `python-sdet-m12`)
- **Playwright Kursu**, Modules 0 to 14 (`playwright-m00` … `playwright-m14`)
- **Python Kursu**, the beginner course that runs in the browser (`python-m00-l01` …): lesson 1 is the pilot
- three short **Module 0 setup videos** for the Playwright course: installing Node.js, VS Code and Git
  on Windows (`playwright-m00-node`, `playwright-m00-vscode`, `playwright-m00-git`), narrated over the
  slides of the install decks

Each video is 1920x1080 with the Azerbaijani voice **Babek** (Microsoft az-AZ-BabekNeural), and
Azerbaijani, Russian and English subtitles. The builder also writes the YouTube title, description
(with links to the lesson page, slides, course and the next and previous lessons, what you need
installed, and chapters from the real timings) and tags.

## Build the videos (on a computer with normal internet)

Needs Python 3.10+, ffmpeg on the PATH and normal internet (Microsoft's voice is fetched online,
free, no account or key).

```bash
git pull origin course-voice
cd course-videos
python -m pip install "edge-tts>=7.3.1" pillow numpy pygments
python build.py --list                       # every lesson id
python build.py python-sdet-m02              # one lesson
python build.py --all                        # every lesson, one after the other
python build.py --all --skip-built           # rerun: only lessons that changed
python build.py --all --out D:\videos\lessons            # put the output somewhere else
```

Older edge-tts versions (7.2.8 and below) get a 403 error from Microsoft. If one lesson fails,
`--all` carries on and lists the failures at the end.

Output, per lesson, in `out/<lesson-id>/` (or the `--out` folder):

| File | What it is |
|---|---|
| `<lesson-id>.mp4` | The video, with the three subtitle tracks built in (AZ is the default) |
| `<lesson-id>.az.srt` / `.ru.srt` / `.en.srt` | Subtitles for YouTube |
| `youtube.txt` | Title, description with chapters, and tags, ready to paste |
| `segments.json` | Timings and text of every segment |
| `clips/` | Cached voice clips; a rerun only re-voices segments whose text changed |

### Long builds, unattended (Windows)

`--all` takes hours. `run-build.ps1` runs a build with the computer kept awake and everything logged:

```powershell
powershell -ExecutionPolicy Bypass -File run-build.ps1 -Lessons playwright-m02,playwright-m03
powershell -ExecutionPolicy Bypass -File run-build.ps1 -Lessons --all,--skip-built -Out D:\videos\lessons
```

`-Lessons` is passed to `build.py` as is (lesson ids or options, comma separated), `-Out` is the output
folder (default `out/`), `-Python` picks another interpreter. Progress goes to `<out>\build.log`; the
last line, `wrapper: build exited with code N`, says it has ended. The keep-awake request ends with the
process and changes no power settings (closing the lid still sleeps the laptop).

If the voice service drops connections, just rerun: voiced segments are cached and only the missing
ones are fetched. The builder already talks to it over IPv4 only, because some networks reset its IPv6
connections.

`python build.py --check --all` needs no internet and no voice: it validates every script, renders
preview frames to `out/<lesson-id>/preview/` (contact sheet `preview.png`), writes each lesson's
`script.md` and an estimated `youtube.txt`.

## Publish on YouTube

All videos are on the channel **AI with Rufat** (`@AIwithRufat`); `youtube-videos.tsv` lists the video of
every lesson. For a new or rebuilt lesson, in YouTube Studio:

1. Check Studio is on the right channel, then upload `<lesson-id>.mp4`.
2. Title, description and tags: paste them from `youtube.txt` unchanged. Stop if it still shows
   `{{CHAPTERS}}` or the title is over 100 characters.
3. Audience: "No, it's not made for kids". Under "Show more": paid promotion **No**, altered or synthetic
   content (AI) **Yes** (the voice is synthetic), video language **Azerbaijani**.
4. Wait for "Checks complete. No issues found", then set the visibility and save.
5. Subtitles (Languages page): upload `.az.srt` as the video-language subtitles, then add Russian and
   English and upload `.ru.srt` and `.en.srt`. An uploaded file is only a draft until you press
   **Publish** in the subtitle editor.
6. Reopen the video and check that the answers from step 3 are still set; Studio sometimes drops them.
7. Add the link to `youtube-videos.tsv` and pass the video id to `<Video id="…">` on the lesson page
   (Azerbaijani and English).

Keep descriptions free of logins and passwords, the demo accounts of TestMarket Lab included: say they
are on the lesson page instead. Before uploading, look through the preview frames and subtitles for
anything personal (real names in terminal prompts, paths, e-mail addresses, tokens).

## A lesson's folder

`lessons/<lesson-id>/`:

| File | What it is |
|---|---|
| `lesson.py` | `META` (course, module, lesson page URL) and `SEGMENTS`: one voice clip each, with `az` (subtitle), `say` (what the voice reads), `ru`, `en` and the `scene` on screen |
| `code/` | Files shown in code scenes (the same code as the lesson page) |
| `outputs/` | Real terminal output, captured by running the lesson's code against TestMarket Lab (first line = the command) |
| `images/` | Real screenshots (TestMarket Lab, reports) |
| `youtube.md` | YouTube title, description and tags; `{{CHAPTERS}}` is filled in at build time |
| `terms.py` | Pronunciations for this lesson's English words (optional) |
| `script.md` | The script as a readable table (made by `--check`) |
| `voice/own/` | Optional: your own recordings (below) |

### Playground scenes (Python Kursu)

The beginner course runs its code in the browser, so its videos show the lesson page's playground
instead of a terminal: a `run` scene draws the code, the **İşə sal** button and the **Nəticə** panel.
`scene=dict(type="run", file="salam.py", out="salam")` types `code/salam.py`, presses the button and shows
`outputs/salam.txt` (the whole file is output: there is no command line). `ready=True` starts with the code
already in the editor, as on the page; `hold=True` shows the code and output in place, with `focus` and
`note` to point at a line. `inputs=["Aysel", "15"]` gives `input()` its values, as the page's
"Daxiletmələr" box does, and shows them beside the button.
Make the outputs with `python run_like_site.py <lesson-id>`: it runs each scene's file the way the page
does (the prompt is printed, the typed value isn't; with no values left `input()` raises `EOFError`;
an error shows as `● ValueError — 2. sətir: ...`, drawn in red; the page itself shows 🔴).
The code font can't draw emoji, so leave them out of the code shown.

## Swap in your own voice for a segment

1. Open the lesson's `script.md` and find the segment, e.g. `s05`. Read the **AZ** line aloud.
2. Save it as `lessons/<lesson-id>/voice/own/s05.wav` (`.mp3` and `.m4a` work too). Any length is
   fine: the scene stretches or shrinks to fit, and the subtitles move with it.
3. Rebuild that lesson. Segments without your recording keep Babek.

## English terms (how the voice says them)

In each segment's `say` text an English term is written in braces, like `{Python}` or `{pytest}`.
`pronunciation.py` holds one respelling for each, in Azerbaijani letters, so the voice says it the
English way (Python → Paytan, Playwright → Pleyrayt, fixture → fiksçər). Fix a respelling there once
and every lesson picks it up; the changed clips re-voice on the next build. Suffixes go right after
the braces: `{pytest}in`. A term with no entry stops the build with its name.

## Other voices

- Banu (female) instead of Babek: `python build.py <ids> --edge-voice az-AZ-BanuNeural`
- `python make_samples.py` makes a 20-second sample of both voices in `samples/`.
- The old offline Turkish voice (`--voice piper`) also needs `pip install piper-tts` and the
  `tr_TR-dfki-medium` model files in `voices/`.
