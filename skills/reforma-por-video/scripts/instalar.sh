#!/bin/bash
# Instala o que os scripts usam. bpy é o Blender como biblioteca (funciona só com CPU) e depende da versão do Python.
P="pip install -q"; python3 -c "import sys; sys.exit(sys.prefix==sys.base_prefix)" || P="pip install -q --break-system-packages"
$P numpy opencv-python-headless shapely openpyxl cairocffi playwright; python3 -m playwright install chromium 2>/dev/null
python3 -c "import bpy" 2>/dev/null || $P bpy
for m in cv2 shapely openpyxl cairocffi playwright bpy; do python3 -c "import $m" 2>/dev/null && echo "ok  $m" || echo "FALTA  $m"; done
