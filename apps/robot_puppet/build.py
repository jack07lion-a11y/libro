"""Hammasini bitta robot.html ga yig'adi: python3 build.py [chiqish]"""
import re, sys, pathlib
d = pathlib.Path(__file__).parent
imports, body = [], []
for name in ("robot.js", "track.js", "app.js"):
    for line in (d / name).read_text().splitlines():
        if line.startswith("import "):
            if '"./' not in line and line not in imports: imports.append(line)
        else:
            body.append(re.sub(r"^export ", "", line))
js = "\n".join(imports + body)
html = (d / "index.html").read_text().replace('<script type="module" src="app.js"></script>', '<script type="module">\n' + js + '\n</script>')
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else d / "robot.html")
out.write_text(html); print(out, len(html))
