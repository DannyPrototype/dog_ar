#!/usr/bin/env python3
"""Verifica la estructura y referencias existentes; no simula pruebas 3D."""
import csv,json,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
errors=[]
for filename in ["CLAUDE.md","PROGRESO.md","manifest.json","CONTROL_CALIDAD.csv"]:
    if not (root/filename).is_file(): errors.append("Falta "+filename)
data=json.loads((root/"manifest.json").read_text())
seen=set()
for item in data["products"]:
    id=item["id"]; base=(root/item["path"]).resolve()
    if id in seen: errors.append("ID duplicado: "+id)
    seen.add(id)
    if not base.is_relative_to(root/"productos"): errors.append("Ruta no válida: "+id); continue
    for sub in ["originales","maestro","texturas","glb","renders","visor","pruebas"]:
        if not (base/sub).is_dir(): errors.append("Falta carpeta: "+id+"/"+sub)
    for label,entry in item.get("assets",{}).items():
        values=entry if isinstance(entry,list) else [entry]
        for path in values:
            f=(root/path).resolve()
            if not f.is_relative_to(base) or not f.is_file(): errors.append("Referencia inválida: "+label+" "+str(path))
with (root/"CONTROL_CALIDAD.csv").open(newline="") as f:
    for row in csv.DictReader(f):
        if row["producto_id"] not in seen: errors.append("QA refiere a producto inexistente")
print("\n".join(errors) if errors else f"Estructura válida; {len(seen)} productos. No certifica calidad 3D, RA ni try-on.")
sys.exit(bool(errors))
