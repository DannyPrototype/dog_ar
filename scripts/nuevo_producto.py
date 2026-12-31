#!/usr/bin/env python3
import argparse, json, re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument("id"); p.add_argument("nombre"); p.add_argument("--categoria",choices=["ropa","accesorios"],required=True)
a=p.parse_args()
if not re.fullmatch(r"DOG_AR-[0-9]{3,}",a.id): p.error("ID esperado: DOG_AR-001")
if not a.nombre.strip(): p.error("Nombre vacío")
manifest=root/"manifest.json"
data=json.loads(manifest.read_text())
dest=root/"productos"/a.id
if dest.exists() or any(x["id"]==a.id for x in data["products"]): p.error("Producto ya existe")
dest.mkdir()
for sub in ["originales","maestro","texturas","glb","renders","visor","pruebas"]:
    (dest/sub).mkdir()
    (dest/sub/".gitkeep").touch()
(dest/"analisis.md").write_text("# Análisis: "+a.nombre+"\n\n- Observaciones: pendiente\n- Medidas verificadas: pendiente\n- Geometría oculta e inferencias: pendiente\n- Materiales: pendiente\n- Try-on aplicable: por determinar\n- Aprobación fase 1: pendiente\n")
data["products"].append({"id":a.id,"name":a.nombre,"category":a.categoria,"size_chart":[],"path":str(dest.relative_to(root)),"phase":1,"approval":"pending","assets":{},"ar":"not_tested","try_on":"undetermined","quality":"not_evaluated"})
tmp=manifest.with_suffix(".tmp")
tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
tmp.replace(manifest)
print(dest)
