"""Hammasini bitta robot.html ga yig'adi: python3 build.py [chiqish]"""
import base64, re, sys, pathlib
d = pathlib.Path(__file__).parent
imports, body = [], []
for name in ("face.js", "robot.js", "track.js", "app.js"):
    for line in (d / name).read_text().splitlines():
        if line.startswith("import "):
            if '"./' not in line and line not in imports: imports.append(line)
        else:
            body.append(re.sub(r"^export ", "", line))
js = "\n".join(imports + body)
html = re.sub(r'<script type="importmap">.*?</script>\n', '', (d / "index.html").read_text()).replace('<script type="module" src="app.js"></script>', '<script type="module">\n' + js + '\n</script>')
glb = base64.b64encode((d / "sayyoh.glb").read_bytes()).decode()
html = html.replace('<script type="module">', '<script>window.__GLB="' + glb + '"</script>\n<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js"}}</script>\n<script type="module">', 1)
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else d / "robot.html")
out.write_text(html); print(out, len(html))
