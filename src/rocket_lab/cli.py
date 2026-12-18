"""CLI: demo | lab <file.json> | grafico [path] | serve | --version [--lang en|pt|es]"""
import json, sys
from . import __version__
from .core import analyze, chart_svg, demo, stages_total_dv
from .server import serve

HEAD = {"en": "Rocket Equation Lab — demo stage", "pt": "Laboratório da Equação do Foguete — estágio demo",
        "es": "Laboratorio de la Ecuación del Cohete — etapa demo"}

def _print_result(r):
    for k, v in r.items():
        print(f"{k}: {v}")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
        if lang not in HEAD:
            print("usage: --lang en|pt|es", file=sys.stderr); return 2
    if not args or args[0] in ("-h", "--help"):
        print(__doc__); return 0
    cmd = args[0]
    try:
        if cmd == "--version":
            print(f"ara1422 {__version__}")
        elif cmd == "demo":
            print(HEAD[lang]); _print_result(demo()["result"])
        elif cmd == "lab":
            with open(args[1], encoding="utf-8") as f:
                data = json.load(f)
            _print_result(analyze(data))
            if data.get("stages"):
                print(f"stages_total_delta_v_m_s: {stages_total_dv(data['stages'])}")
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(chart_svg())
            print(path)
        elif cmd == "serve":
            serve()
        else:
            print(__doc__, file=sys.stderr); return 2
    except (ValueError, KeyError, IndexError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 1
    return 0
