# Lighthouse - GPSR KB

Extension Chrome que inyecta las reglas reales de Cristina Josan (cibotarc)
en el panel de Loupe para clasificaciones GPSR precisas.

## Instalacion (5 minutos)

1. Abre Chrome -> chrome://extensions/
2. Activa Modo desarrollador
3. Clic en Cargar descomprimida
4. Selecciona la carpeta extension/
5. Veras el icono en la toolbar de Chrome

## Cargar KB (primera vez)

1. Corre: python sync_to_extension.py
2. Se genera extension/lighthouse_kb_export.json
3. Abre el popup -> Dashboard -> Dev/Sync -> arrastra el JSON
4. KB cargada con todas las reglas de Cristina

## Uso

- Abre un caso en Paragon
- Loupe analiza el ASIN como siempre
- Lighthouse detecta el ASIN automaticamente
- Si hay regla de Cristina -> banner con clasificacion + fecha + link

## Archivos

- extension/ : Instalar esto en Chrome
- sync_to_extension.py : Exportar Excel a JSON
- README.md : Este archivo
