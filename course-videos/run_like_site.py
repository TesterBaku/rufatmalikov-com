#!/usr/bin/env python3
"""Make the outputs of a Python Kursu lesson's "run" scenes the way the lesson page's playground shows them.

  python run_like_site.py python-m01-l04        # one lesson
  python run_like_site.py --all                 # every lesson that has run scenes

For each run scene (file=..., out=..., optional inputs=[...]) it runs lessons/<id>/code/<file> like the
site's runner does (src/components/python/pyodide-worker.ts): input() prints its prompt with no newline and
takes the next value from `inputs` without echoing it; when `inputs` runs out, input() raises EOFError;
an error is shown as "● <Type> — <N>. sətir: <message>" (the page draws 🔴; the video font can't, so ●).
The output is written to lessons/<id>/outputs/<out>.txt.
"""
import builtins, io, json, os, sys, traceback, contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def run_like_site(code, inputs):
    queue = list(inputs)
    buf = io.StringIO()

    def _input(prompt=""):
        if prompt:
            print(prompt, end="")
        if not queue:
            raise EOFError("EOF when reading a line")
        return queue.pop(0)

    g = {"__name__": "__main__", "__builtins__": builtins.__dict__, "input": _input}
    err = None
    with contextlib.redirect_stdout(buf):
        try:
            exec(compile(code, "<proqram>", "exec"), g)
        except SystemExit:
            pass
        except BaseException as e:
            line = None
            for fr in traceback.extract_tb(e.__traceback__):
                if fr.filename == "<proqram>":
                    line = fr.lineno
            if line is None:
                line = getattr(e, "lineno", None)
            err = (type(e).__name__, e.msg if isinstance(e, SyntaxError) else str(e), line)
    out = buf.getvalue()
    if err:
        if out and not out.endswith("\n"):
            out += "\n"
        where = f" — {err[2]}. sətir" if err[2] is not None else ""
        out += f"● {err[0]}{where}: {err[1]}\n"
    return out


def do_lesson(lid):
    import build
    L = build.Lesson(lid)
    done = {}
    for s in L.segments:
        sc = s["scene"]
        if sc.get("type") != "run":
            continue
        key = sc["out"]
        spec = (sc["file"], tuple(sc.get("inputs", [])))
        if key in done:
            if done[key] != spec:
                raise SystemExit(f"{lid}: output '{key}' is used by two run scenes with different code or inputs")
            continue
        done[key] = spec
        code = open(L.path("code", sc["file"]), encoding="utf-8").read()
        out = run_like_site(code, sc.get("inputs", []))
        os.makedirs(L.path("outputs"), exist_ok=True)
        with open(L.path("outputs", key + ".txt"), "w", encoding="utf-8") as fh:
            fh.write(out if out.strip() else "(nəticə yoxdur)\n")
    print(f"{lid}: {len(done)} outputs")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        raise SystemExit(__doc__)
    if args == ["--all"]:
        import build
        args = [l for l in build.all_lessons() if l.startswith("python-m")]
    for a in args:
        do_lesson(a)
