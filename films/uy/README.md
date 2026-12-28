# Uyimiz (multfilm sahnasi)
Ikki qavatli uy, ichi, hovlisi, ko'chasi. Hammasi `house.py` da (Blender bpy), 1 birlik = 1 m.
- `python3 house.py OUT` -> `OUT/Uy.blend`, `OUT/uy_raw.glb` (~1 daqiqa). Obyekt nomi `qavat__material`.
- `npx -y gltfpack -i OUT/uy_raw.glb -o uy_q.glb -kn -km`; robot: `gltfpack -i apps/robot_puppet/sayyoh.glb -o bot.glb -si 0.12 -sa -kn`
- `python3 web/build.py uy_q.glb bot.glb web/index.html` -> dron sayri sahifasi (shaxsiy artefakt).
