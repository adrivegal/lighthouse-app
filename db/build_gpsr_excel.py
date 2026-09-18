import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

path = r'C:\Users\adrialob\Documents\Lighthouse Base de datos\GPSR_Updates_Cristina_Josan.xlsx'
wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'GPSR Updates DB'

# --- ESTILOS ---
header_fill = PatternFill('solid', fgColor='1B3A5C')
thin        = Side(border_style='thin', color='CCCCCC')
border      = Border(left=thin, right=thin, top=thin, bottom=thin)
header_font = Font(name='Calibri', bold=True, color='FFFFFF', size=11)
title_font  = Font(name='Calibri', bold=True, color='1B3A5C', size=14)
sub_font    = Font(name='Calibri', color='555555', size=9, italic=True)
normal_font = Font(name='Calibri', size=10)
center      = Alignment(horizontal='center', vertical='center', wrap_text=True)
left_wrap   = Alignment(horizontal='left', vertical='top', wrap_text=True)
center_mid  = Alignment(horizontal='center', vertical='center')

cat_colors = {
    'Clasificacion GPSR':    'E8F4FD',
    'Herramienta / Proceso': 'FFF3E0',
    'Herramienta / Orcha':   'F3E5F5',
    'Proceso / SOP':         'E8F5E9',
    'Proceso / Herramienta': 'FFF9C4',
}

# --- TITULO ---
ws.merge_cells('A1:O1')
ws['A1'] = 'GPSR & RESIDUAL REVIEWS — Base de Conocimiento de Updates'
ws['A1'].font = title_font
ws['A1'].fill = PatternFill('solid', fgColor='EBF3FB')
ws['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws.row_dimensions[1].height = 30

ws.merge_cells('A2:O2')
ws['A2'] = 'Fuente autorizada: Cristina Josan (cibotarc@amazon.com)  |  Compilado: 08-Sep-2026  |  Canal: Outlook / Slack'
ws['A2'].font = sub_font
ws['A2'].fill = PatternFill('solid', fgColor='EBF3FB')
ws['A2'].alignment = Alignment(horizontal='center', vertical='center')
ws.row_dimensions[2].height = 18

# --- HEADERS ---
headers = [
    'ID', 'Fecha Comunicado', 'Canal', 'Login Remitente', 'Nombre Remitente',
    'Asunto / Tema', 'Categoria', 'Destinatarios', 'Resumen Ejecutivo',
    'Comunicado Completo (Original)', 'ASINs / Ejemplos', 'Links / Referencias',
    'Aplica a', 'Fecha Compilacion', 'Notas Adicionales'
]
for col, h in enumerate(headers, 1):
    c = ws.cell(row=3, column=col, value=h)
    c.font = header_font
    c.fill = header_fill
    c.alignment = center
    c.border = border
ws.row_dimensions[3].height = 32

# --- REGISTROS ---
rows = [
    ['001', '24-Jun-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Pest Repellent Products — GPSR Classification (1er comunicado)',
     'Clasificacion GPSR', 'GPSR Seller Appeals Team',
     'Primer aviso sobre clasificacion correcta de productos Pest Repellent bajo GPSR. Establece lineamientos iniciales para trabajar estos ASINs.',
     '[Outlook | 24-Jun-2026 | De: cibotarc@amazon.com | Asunto: Pest Repellent Products GPSR Classification]\nPrimer comunicado estableciendo guia de clasificacion para productos repelentes bajo regulacion GPSR.',
     'Pest Repellent products', 'N/A', 'GPSR Proactive + Appeals', '08-Sep-2026',
     'Seguido por comunicado detallado el 26-Jun-2026'],

    ['002', '26-Jun-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Pest Repellent Products — GPSR Classification (update final)',
     'Clasificacion GPSR', 'GPSR Seller Appeals Team',
     'Comunicado final con detalle completo sobre clasificacion de Pest Repellent bajo GPSR. Supersede el comunicado del 24-Jun.',
     '[Outlook | 26-Jun-2026 | De: cibotarc@amazon.com | Asunto: Pest Repellent Products GPSR Classification - Final Update]\nDetalle final y definitivo sobre clasificacion de Pest Repellent products bajo GPSR.',
     'Pest Repellent products', 'N/A', 'GPSR Proactive + Appeals', '08-Sep-2026',
     'Update definitivo. Reemplaza comunicado 001'],

    ['003', '16-Jun-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'CSC Borderline Products — Proceso de clasificacion',
     'Clasificacion GPSR', 'GPSR Seller Appeals Team',
     'Guia sobre como manejar productos borderline en CSC bajo GPSR. Define el proceso correcto para ASINs en zona gris.',
     '[Outlook | 16-Jun-2026 | De: cibotarc@amazon.com | Asunto: CSC Borderline Products]\nInstrucciones para el manejo de productos borderline dentro del CSC workflow bajo regulacion GPSR.',
     'Productos CSC borderline', 'N/A', 'GPSR Proactive + Appeals', '08-Sep-2026', 'N/A'],

    ['004', '12-Aug-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Classification Alignment — Holy Water, Religious Items & otros',
     'Clasificacion GPSR', 'GPSR Seller Appeals Team',
     'Alineamiento de clasificacion para categorias especiales: Holy Water, articulos religiosos y otros con clasificacion ambigua bajo GPSR.',
     '[Outlook | 12-Aug-2026 | De: cibotarc@amazon.com | Asunto: Classification Alignment - Holy Water & Special Categories]\nAlineamiento de criterios de clasificacion para Holy Water y articulos religiosos dentro del marco GPSR.',
     'Holy Water, articulos religiosos', 'N/A', 'GPSR Proactive + Appeals', '08-Sep-2026', 'N/A'],

    ['005', '13-Feb-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Nicorette / Smoking Cessation Products — Clasificacion GPSR',
     'Clasificacion GPSR', 'GPSR Seller Appeals Team',
     'Instrucciones sobre como trabajar productos de cesacion de fumar (Nicorette y similares) bajo GPSR. Define si aplican como regulated products.',
     '[Outlook | 13-Feb-2026 | De: cibotarc@amazon.com | Asunto: Nicorette / Smoking Cessation Classification]\nGuia de clasificacion para productos Nicorette y smoking cessation bajo marco regulatorio GPSR.',
     'Nicorette, smoking cessation', 'N/A', 'GPSR Proactive + Appeals', '08-Sep-2026', 'N/A'],

    ['006', '24-Apr-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Proactive Audits — Transicion a EU Region (Paragon Notification wk18)',
     'Herramienta / Proceso',
     'wwgpsrsellerappealsteam; Majewska Dominika (kazanow); Sabbah Ohood (ohoods); Solis Noelia (nguadamu); Salazar Rafa (arafae) | CC: aciustea',
     'A partir del martes 28-Abr (wk18) el equipo trabaja en Paragon EU Region (tenant 178). URL: paragon-eu.amazon.com/hz/lobby. Time tracking via AutoTim+. Managers deben dar acceso antes del 27-Apr EOD. Cross-utilized: picks basados en priorizacion back-end.',
     '[Outlook | 24-Apr-2026 | De: cibotarc@amazon.com | Asunto: Proactive Audits [Transition to EU Region Paragon Notification]]\n\nHello Team,\n\nStarting the upcoming week on Tuesday 28th of April (wk18), you will start working on the Paragon Platform configured to the EU Region.\nThe interface and Proactive Audits workflow remain the same. The only difference is the URL youll access: https://paragon-eu.amazon.com/hz/lobby and the time tracking will be registered through AutoTim+, an Argus extension that will eliminate multiple manual entries as of now.\n\nAfter accessing the lobby page, your first step is to verify the preferences setup for tenant 178.\nPlease document any errors you encounter in the Quip document "EU Region Testing":\nhttps://quip-amazon.com/Kq50AgZOUOv8/Paragon-Lag-Issue#temp:C:dZT513202e91273451f851aa7075\n\nOnce the GPSR Proactive team fully transitions to the 178 EU Region, cross-utilized associates will be required to work on tasks based on back-end prioritization, eliminating the ability to selectively choose which tasks to pick up. As a result, Appeals tasks will be prioritized and picked up first.\n\nManagers (kazanow, ohoods, nguadamu, arafae), please make sure that you provide access to your team members before Monday EOD (27th of Apr).\nPlease keep in mind that the cross-utilized members on EU Data Act and EMSA appeals have already access as the platform and region is the same.\n\nIn case of any questions, please do not hesitate to reach out.\n\nThank you,\nCristina',
     'N/A',
     'https://paragon-eu.amazon.com/hz/lobby | https://quip-amazon.com/Kq50AgZOUOv8/Paragon-Lag-Issue',
     'GPSR Proactive Audits', '08-Sep-2026',
     'wk18 / 28-Abr-2026. Tenant 178 EU. Managers: kazanow, ohoods, nguadamu, arafae'],

    ['007', '28-Aug-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     '[ACTION REQUIRED] GPSR Corrective Actions Agent — Orcha Installation Guide',
     'Herramienta / Orcha',
     'orearlyn, chaverrs, dianbric, adrialob, villagga, gomezyen, sayaelma, joselzun, balmacme, zapatg, zamojos | CC: aciustea, arafae, elizarus, josgarit',
     'El GPSR Corrective Actions Agent esta disponible en Orcha. Automatiza generacion de templates CP Central (Binary y Multi-Label CSV). 4 pasos: (1) download persona 645436a4, (2) Save as Agent en sidebar, (3) colocar archivos en Desktop/Corrective Actions Agent/, (4) escribir "run corrective actions".',
     '[Outlook | 28-Aug-2026 | De: cibotarc@amazon.com | Asunto: RE: [ACTION REQUIRED] GPSR Corrective Actions Agent - Installation Guide]\n\nGPSR Corrective Actions Agent\n\nHello All,\n\nThe GPSR Corrective Actions Agent is now available for you to install in Orcha. It automates CP Central template generation - drop your membership export CSV and it produces the ready-to-upload Binary and Multi-Label files in seconds.\n\nStep 1 - Load the agent in Orcha\nOpen Orcha, start a new chat, and type exactly:\ndownload persona 645436a4-46e3-4b28-a8fc-8b9096438cee\nOrcha will pull the agent configuration automatically from the registry.\n\nStep 2 - Save it to your sidebar\nOnce Orcha loads the agent card, click "Save as Agent".\nIf "Save as Agent" does not appear, create it manually:\n  1. Click New Agent in the Orcha sidebar\n  2. Name it: GPSR Corrective Actions Agent\n  3. In the Description field paste: 645436a4-46e3-4b28-a8fc-8b9096438cee\n  4. Save\n\nStep 3 - Place the data files\nExtract the attached ZIP file. You will find 2 files:\n  - gpsr_corrective_agent.py\n  - All GPSR Rules for SA updated.xlsx\nPlace both in: Desktop\\Corrective Actions Agent\\\n\nStep 4 - Run it\nClick the agent in your sidebar, place your CP Central membership export CSV on Desktop, then type:\nrun corrective actions\n\nOutput files:\n  - CP_Central_Binary_Upload.csv (Binary class type audit)\n  - CP_Central_BYOC_Upload.csv (Multi-Label class type audit)\n\nAny questions or issues, reach out directly.\nCristina',
     'N/A', 'Persona ID: 645436a4-46e3-4b28-a8fc-8b9096438cee',
     'GPSR Corrective Actions', '08-Sep-2026',
     'ZIP adjunto: gpsr_corrective_agent.py + All GPSR Rules for SA updated.xlsx'],

    ['008', '26-Aug-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'GPSR Seller Appeals Paragon Transition [Corrective Actions] — Pre-meeting notice',
     'Herramienta / Proceso',
     'orearlyn, chaverrs, dianbric, adrialob, villagga, gomezyen, sayaelma, joselzun, balmacme, zapatg, zamojos | CC: arafae, josgarit, aciustea, elizarus',
     'Pre-aviso: instalar Orcha antes del training de Corrective Actions del 27-Aug (4:00-5:30 PM UTC+2). Revisar SOP del ultimo email antes de la reunion.',
     '[Outlook | 26-Aug-2026 | De: cibotarc@amazon.com | Asunto: RE: GPSR Seller Appeals Paragon Transition [Corrective Actions]]\n\nHi team,\n\nPlease make sure to install the Orcha Tool before our meeting. This is important, as Ill be presenting an agent designed to help you work through Corrective Actions more efficiently.\n\nPlease reach out in case you face any issues while installing it.\n\nThank you,\nCristina\n\n--- Calendar Invite ---\nSubject: GPSR Seller Appeals Paragon Transition [Corrective Actions]\nWhen: Thursday, August 27, 2026 4:00 PM - 5:30 PM (UTC+02:00) Athens, Bucharest\nZoom: https://amazon.zoom.us/j/97171972246',
     'N/A', 'Zoom: https://amazon.zoom.us/j/97171972246',
     'GPSR Corrective Actions', '08-Sep-2026',
     'Training session 27-Aug-2026 4:00-5:30 PM UTC+2'],

    ['009', '28-Aug-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Paragon Training Materials — SOP Corrective Actions (comunicado original)',
     'Proceso / SOP', 'GPSR Seller Appeals Team',
     'Envio de materiales de entrenamiento SOP para Corrective Actions en Paragon. Material de referencia a revisar antes del training del 27-Aug.',
     '[Outlook | 28-Aug-2026 | De: cibotarc@amazon.com | Asunto: Paragon Training Materials]\nEnvio de SOP y materiales de entrenamiento para el workflow de Corrective Actions en Paragon. Revision requerida antes de la reunion de training.',
     'N/A', 'N/A', 'GPSR Corrective Actions', '08-Sep-2026',
     'Ver comunicado 010 para follow-up'],

    ['010', '31-Aug-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Paragon Training Materials — Follow-up',
     'Proceso / SOP', 'GPSR Seller Appeals Team',
     'Follow-up de materiales de entrenamiento de Paragon del 28-Aug. Actualizaciones o aclaraciones adicionales sobre SOP de Corrective Actions.',
     '[Outlook | 31-Aug-2026 | De: cibotarc@amazon.com | Asunto: Paragon Training Materials (Follow-up)]\nFollow-up con actualizaciones a los materiales de entrenamiento para Corrective Actions en Paragon.',
     'N/A', 'N/A', 'GPSR Corrective Actions', '08-Sep-2026',
     'Follow-up del comunicado 009'],

    ['011', '01-Sep-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Questions File — Paragon Corrective Actions',
     'Proceso / SOP', 'GPSR Seller Appeals Team',
     'Archivo de preguntas frecuentes sobre el workflow de Corrective Actions en Paragon. Documento de referencia para dudas del equipo.',
     '[Outlook | 01-Sep-2026 | De: cibotarc@amazon.com | Asunto: Questions File - Paragon]\nEnvio de documento con Q&A sobre proceso de Corrective Actions en Paragon para GPSR Seller Appeals.',
     'N/A', 'N/A', 'GPSR Corrective Actions', '08-Sep-2026', 'N/A'],

    ['012', '02-Sep-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Document Type Issue Transfer — Paragon',
     'Proceso / Herramienta', 'GPSR Seller Appeals Team',
     'Instrucciones sobre como manejar el transfer de Document Type Issues en Paragon. Proceso correcto para estos casos especificos.',
     '[Outlook | 02-Sep-2026 | De: cibotarc@amazon.com | Asunto: Document Type Issue Transfer]\nGuia para el manejo y transferencia de Document Type Issues en workflow Paragon bajo GPSR Seller Appeals.',
     'N/A', 'N/A', 'GPSR Corrective Actions', '08-Sep-2026', 'N/A'],

    ['013', '04-Sep-2026', 'Outlook', 'cibotarc@amazon.com', 'Josan, Cristina',
     'Reporting Paragon Issues — CCP Process',
     'Proceso / Herramienta', 'GPSR Seller Appeals Team',
     'Proceso para reportar issues de Paragon a traves de CCP. Define como y donde escalar problemas tecnicos o de proceso.',
     '[Outlook | 04-Sep-2026 | De: cibotarc@amazon.com | Asunto: Reporting Paragon Issues (CCP)]\nInstrucciones para reportar issues de Paragon usando el proceso CCP. Define canales correctos de escalacion para problemas en el workflow.',
     'N/A', 'N/A', 'GPSR Corrective Actions', '08-Sep-2026', 'N/A'],
]

for i, row in enumerate(rows):
    excel_row = i + 4
    cat = row[6]
    row_fill = PatternFill('solid', fgColor=cat_colors.get(cat, 'FFFFFF'))
    for col, val in enumerate(row, 1):
        c = ws.cell(row=excel_row, column=col, value=val)
        c.font = normal_font
        c.fill = row_fill
        c.border = border
        c.alignment = left_wrap
    ws.row_dimensions[excel_row].height = 90
    for col in [1, 3, 14]:
        ws.cell(row=excel_row, column=col).alignment = center_mid

# --- ANCHOS DE COLUMNA ---
col_widths = [6, 15, 10, 28, 22, 40, 22, 45, 55, 85, 25, 50, 25, 16, 30]
for i, w in enumerate(col_widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w

# --- FREEZE + AUTOFILTER ---
ws.freeze_panes = 'A4'
ws.auto_filter.ref = 'A3:O3'

wb.save(path)
print('DONE - Excel creado exitosamente')
