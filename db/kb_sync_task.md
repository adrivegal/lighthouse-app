# TASK: Sincronizar la KB de Lighthouse desde el plan de diff

Sos Orcha corriendo en modo headless para sincronizar la Knowledge Base de
Lighthouse en Agent Registry. NO inventes datos. NO toques AWS. Solo ejecutás
el plan ya calculado.

## Contexto
- KB objetivo: `kb-7a757a1a-f5c5-4e1f-843e-ffdfb772abc1`
- Plan de diff: `C:\Users\adrialob\Documents\Lighthouse Base de datos\kb_sync_plan.json`
  (lo generó `lighthouse_kb_prep.py` justo antes; contiene to_add / to_update / to_delete)
- Mapa 1:1: `C:\Users\adrialob\Documents\Lighthouse Base de datos\kb_doc_map.json`
  (record ID -> docId + hash + estado)

## Pasos (en orden)
1. Verificá auth: `ar_status`. Si no estás autenticado, `ar_login` y frená hasta completarlo.
2. Leé `kb_sync_plan.json`.
3. Si to_add, to_update y to_delete están los tres vacíos -> respondé
   "KB ya sincronizada, nada que hacer" y terminá.
4. Para cada item de **to_delete**: `ar_knowledge_base(action="delete_doc", id=KB, doc_id=old_docId, confirm=True)`.
   Quitá ese record del mapa (o marcá docId=null).
5. Para cada item de **to_update**: PRIMERO `delete_doc` del `old_docId`, LUEGO
   `ar_knowledge_base(action="add_doc", id=KB, path=<path>, content_type="text/plain")`.
   Guardá el nuevo docId + hash + estado en el mapa.
6. Para cada item de **to_add**: `ar_knowledge_base(action="add_doc", id=KB, path=<path>, content_type="text/plain")`.
   Guardá docId + hash + estado en el mapa.
7. Reescribí `kb_doc_map.json` con los cambios.
8. Verificá con 1-2 `ar_knowledge_base(action="query", ...)` sobre categorías que cambiaron.
9. Reportá: cuántos add/update/delete se aplicaron y confirmación de la query.

## Reglas duras
- NADA de deploy público, NADA de AWS CLI/CloudFormation, NADA de tunneling.
- Si `add_doc` falla, reintentá 1 vez; si vuelve a fallar, frená y reportá (no borres el mapa).
- El orden importa: en to_update SIEMPRE delete antes de add para no duplicar.

## Regla de COMPILACION (aplica al armar registros ANTES del sync)
- **UN REGISTRO POR DECISION.** Si un correo/mensaje trae varias categorias, NO mezclar
  en un registro gigante: crear un registro (ID) por cada decision, cada uno con SUS
  propios ASINs, clasificacion y permalink. En Notas Adicionales de cada uno anotar
  `mismo correo origen: [asunto | fecha]` para trazabilidad.
- Esto evita contaminacion cruzada de columnas (caso #024 zapatos contaminado con datos
  de #039 color catcher). Ver REGLAS_COMPILACION.md para el detalle completo.
