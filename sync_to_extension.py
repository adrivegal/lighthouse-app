#!/usr/bin/env python3
"""
sync_to_extension.py - Lighthouse GPSR
Exporta el Excel a JSON para cargar en la extension.
Uso: python sync_to_extension.py
"""
import json, sys, os
from pathlib import Path
from datetime import datetime

EXCEL_PATH = Path(r"C:\Users\adrialob\Documents\Lighthouse Base de datos\GPSR_Updates_Cristina_Josan.xlsx")
OUT_PATH = Path(__file__).parent / "extension" / "lighthouse_kb_export.json"

COLUMN_MAP = {
    "ID": "id",
    "Fecha Comunicado": "date",
    "Canal": "channel",
    "Login Remitente": "sender_login",
    "Nombre Remitente": "sender_name",
    "Asunto/Tema": "subject",
    "Categoria": "classification",
    "Destinatarios": "recipients",
    "Resumen Ejecutivo": "summary",
    "Comunicado Completo": "full_text",
    "ASINs/Ejemplos": "asins",
    "Links/Referencias": "permalink",
    "Aplica a": "applies_to",
    "Fecha Compilacion": "compiled_date",
    "Notas Adicionales": "notes",
    "Observacion/Decision Clave (EN)": "key_decision"
}

try:
    import openpyxl
except ImportError:
    print("Instalando openpyxl...")
    os.system("pip install openpyxl -q")
    import openpyxl

def main():
    if not EXCEL_PATH.exists():
        print(f"ERROR: No se encuentra {EXCEL_PATH}")
        sys.exit(1)
    print(f"Leyendo: {ERCECEL_PATH/name}...")
    wb = openpyxl.load_workbook(EXCEL_PATH, read_only=True, data_only=True)
    ws = wb["GPSR Updates DB"]
    rows = list(ws.iter_rows(values_only=True))
    headers = [str(h or '').strip() for h in rows[0]]
    records = []
    for row_vals in rows[1:]:
        if not any(row_vals): continue
        raw = dict(zip(headers, row_vals))
        normalized = {}
        for excel_col, json_key in COLUMN_MAP.items():
            val = raw.get(excel_col, '')
            if hasattr(val, 'strftime'): val = val.strftime('%Y-%m-%d')
            normalized[json_key] = str(val or '').strip()
        if normalized.get('id') or normalized.get('subject'):
            records.append(normalized)
    OUT_PATH.parent.mkdir(exist_ok=True)
    export = {
        "version": datetime.now().isoformat(),
        "source": str(EXCEL_PATH),
        "compiled_by": "adrialob",
        "count": len(records),
        "records": records
    }
    with open(OUT_PATH, 'w', encoding='utf-8') as f:
        json.dump(export, f, ensure_ascii=False, indent=2)
    print(f"OK: {len(records)} registros -> {OUT_PATH}")

if __name__ == "__main__":
    main()
