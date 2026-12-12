import base64, json, pathlib, sys
src, out, name = sys.argv[1], sys.argv[2], sys.argv[3]
url = sys.argv[4] if len(sys.argv) > 4 else ""
schems = [[pathlib.Path(f).stem, f] for f in sys.argv[4:]] if len(sys.argv) > 5 else []
t = pathlib.Path("narzedzia/nrg_tool.tpl.html").read_text(encoding="utf-8")
info = json.loads(pathlib.Path("narzedzia/nrg_info.json").read_text(encoding="utf-8"))
info.setdefault("18:13", ["Liście świerkowe", "#35572f"])
raw = "" if url else base64.b64encode(pathlib.Path(src).read_bytes()).decode()
t = t.replace("__INFO__", json.dumps(info, ensure_ascii=False)).replace("__FILE__", raw).replace("__NAME__", name).replace("__URL__", url).replace("__SCHEMS__", json.dumps(schems))
pathlib.Path(out).write_text(t, encoding="utf-8")
print(out, len(t))
