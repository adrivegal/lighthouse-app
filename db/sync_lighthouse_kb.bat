@echo off
REM ============================================================
REM  Lighthouse KB Sync - 1 clic
REM  1) Corre el motor de diff (offline): Excel -> kb_sync_plan.json
REM  2) Lanza Orcha headless para aplicar el plan en la KB (Midway)
REM ============================================================
setlocal
set BASE=C:\Users\adrialob\Documents\Lighthouse Base de datos
cd /d "%BASE%"

echo.
echo [1/2] Calculando diff desde el Excel (offline)...
python -B "%BASE%\lighthouse_kb_prep.py"
if errorlevel 1 (
  echo ERROR al generar el plan. Abortando.
  pause & exit /b 1
)

echo.
echo [2/2] Aplicando plan en la KB via Orcha headless...
echo      (requiere sesion Midway valida; si pide login, segui el navegador)
orcha --headless --task "%BASE%\kb_sync_task.md"
if errorlevel 1 (
  echo ERROR en el sync headless. Revisa kb_sync_plan.json y volve a intentar.
  pause & exit /b 1
)

echo.
echo ============================================================
echo  Sync completo. Revisa el reporte de Orcha arriba.
echo ============================================================
pause
endlocal
