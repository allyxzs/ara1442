import json, sys
from . import __version__
from .core import analyze, demo, grafico_svg
LABELS={"en":{"z":"redshift z","v":"recession velocity (km/s)","d":"distance (Mpc, approx.)","t":"lookback (Gyr, approx.)"},
"pt":{"z":"redshift z","v":"velocidade de recessão (km/s)","d":"distância (Mpc, aprox.)","t":"retrospecto (Gyr, aprox.)"},
"es":{"z":"corrimiento z","v":"velocidad de recesión (km/s)","d":"distancia (Mpc, aprox.)","t":"retrospectiva (Gyr, aprox.)"}}
def show(r,lang):
    l=LABELS.get(lang,LABELS["en"])
    print("%s: %s"%(l["z"],r["redshift_z"]));print("%s: %s"%(l["v"],r["velocity_km_s"]))
    print("%s: %s"%(l["d"],r["distance_mpc"]));print("%s: %s"%(l["t"],r["lookback_gyr"]))
    print(json.dumps(r))
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv); lang="en"
    if "--lang" in argv:
        i=argv.index("--lang"); lang=argv[i+1] if i+1<len(argv) else "en"; del argv[i:i+2]
    if not argv or argv[0] in ("-h","--help"):
        print("usage: ara1442 demo|calc <file.json>|grafico [path]|serve|--version [--lang en|pt|es]"); return 0
    cmd=argv[0]
    if cmd=="--version": print("ara1442 "+__version__)
    elif cmd=="demo": show(demo(),lang)
    elif cmd=="calc":
        d=json.load(open(argv[1],encoding="utf-8"))
        show(analyze(float(d["observed_nm"]),float(d["rest_nm"]),float(d.get("h0",70))),lang)
    elif cmd=="grafico":
        path=argv[1] if len(argv)>1 else "assets/grafico.svg"
        open(path,"w",encoding="utf-8").write(grafico_svg()); print("wrote "+path)
    elif cmd=="serve":
        from .web import serve; serve()
    else: print("unknown command: "+cmd); return 2
    return 0
