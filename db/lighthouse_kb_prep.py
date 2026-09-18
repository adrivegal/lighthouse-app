# -*- coding: utf-8 -*-
"""
Lighthouse KB Sync — PREP (motor de diff, 100% offline, sin nube).
Lee el Excel, regenera los docs de cada registro elegible, compara hashes
contra kb_doc_map.json y escribe kb_sync_plan.json con lo que hay que
agregar / actualizar / borrar en la KB. NO toca la nube (eso lo hace el
agente via orcha --headless, porque el paso a la KB requiere Midway).

Reglas de elegibilidad para la KB:
  - Categoria Producto (col 17) NO empieza con 'N/A'  (procesos/tools NO van)
  - Estado Aprobacion (col 19) in {APROBADO, PENDING}  (HISTORICO / vacio NO van)
"""
import openpyxl, os, json, hashlib, datetime

BASE = r"C:\Users\adrialob\Documents\Lighthouse Base de datos"
XLSX = os.path.join(BASE, "GPSR_Updates_Cristina_Josan.xlsx")
OUT  = os.path.join(BASE, "kb_sync")
MAPF = os.path.join(BASE, "kb_doc_map.json")
PLAN = os.path.join(BASE, "kb_sync_plan.json")
KBID = "kb-7a757a1a-f5c5-4e1f-843e-ffdfb772abc1"
os.makedirs(OUT, exist_ok=True)

wb = openpyxl.load_workbook(XLSX, data_only=True)
ws = wb["GPSR Updates DB"]
hdr = None
for r in range(1, ws.max_row + 1):
    if str(ws.cell(r, 1).value or "").strip() == "ID":
        hdr = r; break

def v(r, c):
    x = ws.cell(r, c).value
    if x is None: return ""
    if isinstance(x, datetime.datetime): return x.strftime("%b-%Y")
    return str(x).strip()

def approved_doc(r, rid):
    return (f"LIGHTHOUSE GPSR RECORD - ID {rid} [ESTADO: APROBADO]\n"
            f"Categoria Producto: {v(r,17)}\nClasificacion GPSR vigente: {v(r,18)}\n"
            f"Regla / Decision: {v(r,16)}\nResumen: {v(r,9)}\nASINs / Ejemplos: {v(r,11)}\n"
            f"Comunicado completo: {v(r,10)}\nNotas: {v(r,15)}\n"
            f"Fuente: {v(r,3)} | Fecha comunicado: {v(r,2)} | Remitente: {v(r,5)} ({v(r,4)}) | Aplica a: {v(r,13)}\n"
            f"Links: {v(r,12)}\nCompilado: {v(r,14)}\n")

def pending_doc(r, rid):
    return (f"LIGHTHOUSE GPSR RECORD - ID {rid} [ESTADO: PENDING / REQUEST ABIERTO]\n"
            f"Categoria / Tema: {v(r,17) or v(r,6)}\n"
            f"Canal fuente: {v(r,3)} | Fecha comunicado: {v(r,2)} | Remitente: {v(r,5)} ({v(r,4)})\n"
            f"AVISO A ASOCIADOS: Ya existe un request abierto para esta categoria (registro {rid}, desde {v(r,2)}). "
            f"NO hagas doble submission. Consulta el estado con adrialob antes de escalar de nuevo a Cristina.\n"
            f"Clasificacion vigente: PENDING (no confirmada).\n")

# build current desired state
desired = {}
for r in range(hdr + 1, ws.max_row + 1):
    if not any(v(r, c) for c in range(1, 19)): continue
    rid = v(r, 1)
    if not rid: continue
    estado = v(r, 19)
    prodcat = v(r, 17)
    if prodcat.upper().startswith("N/A"): continue      # proceso/tool
    if estado not in ("APROBADO", "PENDING"): continue   # HISTORICO / vacio
    txt = approved_doc(r, rid) if estado == "APROBADO" else pending_doc(r, rid)
    open(os.path.join(OUT, f"{rid}.txt"), "w", encoding="utf-8").write(txt)
    desired[rid] = {"hash": hashlib.md5(txt.encode()).hexdigest(),
                    "estado": estado, "path": os.path.join(OUT, f"{rid}.txt")}
wb.close()

# load current map (record -> docId + hash)
current = json.load(open(MAPF, encoding="utf-8")) if os.path.exists(MAPF) else {}

to_add, to_update, to_delete = [], [], []
for rid, d in desired.items():
    old = current.get(rid)
    if not old or not old.get("docId"):
        to_add.append({"id": rid, "path": d["path"], "hash": d["hash"], "estado": d["estado"]})
    elif old.get("hash") != d["hash"]:
        to_update.append({"id": rid, "path": d["path"], "hash": d["hash"],
                          "estado": d["estado"], "old_docId": old["docId"]})
# records that were in KB but no longer desired (e.g. turned HISTORICO / N/A)
for rid, old in current.items():
    if old.get("docId") and rid not in desired:
        to_delete.append({"id": rid, "old_docId": old["docId"]})

plan = {"kb": KBID, "generated": datetime.datetime.now().isoformat(timespec="seconds"),
        "to_add": to_add, "to_update": to_update, "to_delete": to_delete}
json.dump(plan, open(PLAN, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

print("=== LIGHTHOUSE KB SYNC PLAN ===")
print(f"KB: {KBID}")
print(f"Registros elegibles (APROBADO+PENDING): {len(desired)}")
print(f"  + ADD    : {len(to_add)} -> {[x['id'] for x in to_add]}")
print(f"  ~ UPDATE : {len(to_update)} -> {[x['id'] for x in to_update]}")
print(f"  - DELETE : {len(to_delete)} -> {[x['id'] for x in to_delete]}")
print(f"Plan escrito en: {PLAN}")
if not (to_add or to_update or to_delete):
    print(">>> KB YA ESTA SINCRONIZADA. Nada que subir.")
