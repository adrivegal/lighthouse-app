# Reglas de compilación — Lighthouse GPSR DB

_Última actualización: 16-Sep-2026_

## Regla 1 — Un registro por decisión (anti-contaminación)
Cuando un correo o mensaje de Cristina trae **varias categorías / decisiones**
(ej. el correo "Classification Alignment" traía holy water + sealants + carpets;
o el de BMVD con bundles + digital content), NO se compila en un registro gigante.

**Se hace así:**
1. **Un registro (ID) por cada decisión/categoría**, nunca mezclados.
2. Procesar **cada categoría en su propio paso**: extraer → asignar ID → guardar → siguiente.
   Así cada registro queda con SUS ASINs, SU clasificación y SU permalink, sin pisarse.
3. Si el correo tiene 5 reglas → salen 5 registros. En la columna **Notas Adicionales**
   de cada uno agregar: `mismo correo origen: [asunto | fecha]` para preservar la
   trazabilidad de que vinieron juntos.

**Por qué:** evita la contaminación cruzada de columnas (lo que pasó con #024 zapatos
que quedó con ASIN/link de #039 color catcher por un export mal alineado). Un registro
por decisión = imposible que los datos de una categoría contaminen a otra.

## Regla 2 — Trazabilidad obligatoria (audit trail)
Cada registro DEBE tener: login remitente + nombre remitente + fecha comunicado +
fecha compilación + canal (Slack/Outlook) + asunto/permalink exacto. Sin excepción.

## Regla 3 — Fuentes autorizadas
Solo **cibotarc** (Cristina Josan) y **josgarit** (Andres Lopez) son submitters
autorizados de clasificaciones finales. Relay de terceros (ej. orearlyn) se acepta
solo si la cita es textual de Cristina y se marca "relay" en la procedencia.

## Regla 4 — Nunca inventar
Solo texto literal de la fuente. Si falta el texto original o el ASIN → estado PENDING
+ banner en KB avisando "request abierto, no dupliques". Nunca rellenar con supuestos.

## Regla 5 — La más reciente gana
Ante múltiples clasificaciones históricas de una misma categoría, la más reciente de
Cristina es la vigente. Las anteriores se conservan como HISTORICO (protección de
agentes ante QA), fuera de la KB.
