import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

path = r'C:\Users\adrialob\Documents\Lighthouse Base de datos\GPSR_Updates_Cristina_Josan.xlsx'
wb = openpyxl.load_workbook(path)
ws = wb['GPSR Updates DB']

# --- ESTILOS ---
thin        = Side(border_style='thin', color='CCCCCC')
border      = Border(left=thin, right=thin, top=thin, bottom=thin)
normal_font = Font(name='Calibri', size=10)
left_wrap   = Alignment(horizontal='left', vertical='top', wrap_text=True)
center_mid  = Alignment(horizontal='center', vertical='center')

cat_colors = {
    'Clasificacion GPSR':    'E8F4FD',
    'Herramienta / Proceso': 'FFF3E0',
    'Herramienta / Orcha':   'F3E5F5',
    'Proceso / SOP':         'E8F5E9',
    'Proceso / Herramienta': 'FFF9C4',
    'Proceso / Volumen':     'FCE4EC',
    'Referencia / Wiki':     'E0F2F1',
}

# Encontrar la ultima fila con datos
last_row = ws.max_row

# --- NUEVOS REGISTROS SLACK ---
slack_rows = [
    ['014', '08-Sep-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Cases without Decision Tree — Report URL to Tech',
     'Herramienta / Proceso',
     '#ww-gpsr-appeals-teams',
     'Si al trabajar casos GPSR Seller Appeals se recibe un caso sin decision tree, enviar el URL link a Cristina para que lo comparta con Tech para investigacion.',
     '[Slack | 08-Sep-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-teams]\n\nhello team, while working on GPSR Seller Appeals cases, if you receive a case without decision tree, please send me the URL link, I\'ll share with tech for investigation',
     'Casos sin decision tree', 'https://amzn-wwc.slack.com/archives/C09LZ6YUXA9/p1788853153887889',
     'GPSR Seller Appeals', '08-Sep-2026', 'Escalacion a Tech via Cristina'],

    ['015', '26-Aug-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'New Volumes Proactive Audits — POV Links por Product Type',
     'Referencia / Wiki',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Se agregan nuevos volumenes a Proactive Audits. Cristina comparte links de POVs por tipo de producto como recordatorio: PPE, Electronics, Automotive. Cada uno con seccion especifica de Seller Appeals.',
     '[Slack | 26-Aug-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nHello team! I will add some new volumes into Proactive Audits. My suggestion is to go through the following POVs as a reminder for the type of products falling under each product type and risk:\n\nPPE: https://w.amazon.com/bin/view/RISC_POV/PPE#HDOWNSTREAMINFORMATION28SellerAppeals29\nSection: DOWNSTREAM INFORMATION (Seller Appeals)\n\nElectronics: https://w.amazon.com/bin/view/RISC_GP_GPSR_EMSA\nSection: 3. DOWNSTREAM SPECIFICITIES (Seller Appeals)\n\nAutomotive: https://w.amazon.com/bin/view/RISC_POV/BYOC_Automotive/#HDOWNSTREAMSPECIFICITIES28SellerAppeals29\nSection: 3 DOWNSTREAM SPECIFICITIES (Seller Appeals)',
     'PPE, Electronics, Automotive',
     'PPE: https://w.amazon.com/bin/view/RISC_POV/PPE | Electronics: https://w.amazon.com/bin/view/RISC_GP_GPSR_EMSA | Automotive: https://w.amazon.com/bin/view/RISC_POV/BYOC_Automotive',
     'GPSR Proactive Audits', '08-Sep-2026',
     'POVs de referencia por product type para Seller Appeals'],

    ['016', '29-Jul-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'RISC_GP_GPSR_EMSA Wiki — Re-check Guidance',
     'Referencia / Wiki',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina indica al equipo re-verificar la informacion en la wiki RISC_GP_GPSR_EMSA y confirmar si hay guidance disponible para el tema consultado.',
     '[Slack | 29-Jul-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhttps://w.amazon.com/bin/view/RISC_GP_GPSR_EMSA\nplease re-check the information here and let me know if there is no guidance on this',
     'N/A', 'https://w.amazon.com/bin/view/RISC_GP_GPSR_EMSA',
     'GPSR Proactive + Appeals', '08-Sep-2026',
     'Referencia directa a wiki RISC_GP_GPSR_EMSA'],

    ['017', '22-May-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Clasificacion 1K ASINs GPSR — Voluntarios',
     'Proceso / Volumen',
     '#gp-gpsr-sellerappeals-awesome-team',
     'Cristina solicita voluntarios para tomar clasificacion de 1,000 ASINs con GPSR mindset. Requiere decisiones precisas.',
     '[Slack | 22-May-2026 | De: cibotarc | Canal: #gp-gpsr-sellerappeals-awesome-team]\n\nhey team, cine ar vrea sa preia clasificare 1k pentru GPSR, am nevoie de decizii accurate?',
     '1,000 ASINs GPSR', 'N/A',
     'GPSR Clasificacion', '08-Sep-2026',
     'Mensaje en rumano. Clasificacion con GPSR mindset'],

    ['018', '02-Apr-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'GPSR Scope Quip — Referencia de informacion',
     'Referencia / Wiki',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina comparte link al Quip de GPSR scope como referencia de informacion para el equipo.',
     '[Slack | 02-Apr-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello team, please look for the information available here https://quip-amazon.com/KJJYAyagKkkW/GPSR-scope#temp:C:NXZ3efb9b94650c44b6abbdc3a48',
     'N/A', 'https://quip-amazon.com/KJJYAyagKkkW/GPSR-scope#temp:C:NXZ3efb9b94650c44b6abbdc3a48',
     'GPSR Proactive + Appeals', '08-Sep-2026', 'N/A'],

    ['019', '24-Mar-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Clasificacion 1500 ASINs GPSR via CRISP — Voluntarios',
     'Proceso / Volumen',
     '#gp-gpsr-sellerappeals-awesome-team',
     'Cristina solicita 2 voluntarios para clasificar 1,500 ASINs cada uno con GPSR Mindset (igual que Proactive Audits) pero fuera de Paragon, usando CRISP.',
     '[Slack | 24-Mar-2026 | De: cibotarc | Canal: #gp-gpsr-sellerappeals-awesome-team]\n\nhello team! am nevoie de 2 persoane voluntare pentru clasificare a cate 1500 ASINs cu GPSR Mindset, fix ca pe proactive. doar ca clasificarea va fi outside Paragon, prin CRISP',
     '1,500 ASINs GPSR x 2 personas', 'N/A',
     'GPSR Clasificacion', '08-Sep-2026',
     'Herramienta: CRISP (fuera de Paragon). Mensaje en rumano'],

    ['020', '13-Mar-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'GPSR Proactive Cases — Solo cuando no hay Appeals',
     'Proceso / SOP',
     '#gp-gpsr-sellerappeals-awesome-team',
     'Aclaracion de proceso: los casos de GPSR Proactive deben tomarse SOLO cuando no hay casos de Appeals disponibles. Appeals tiene prioridad.',
     '[Slack | 13-Mar-2026 | De: cibotarc | Canal: #gp-gpsr-sellerappeals-awesome-team]\n\nnormal ar trebui sa primiti cazuri de pe GPSR Proactive doar in momentul in care nu sunt appeals',
     'N/A', 'N/A',
     'GPSR Proactive + Appeals', '08-Sep-2026',
     'Regla de priorizacion: Appeals > Proactive. Mensaje en rumano'],

    ['021', '19-Jan-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Rework Quip 2026 — Sheet para ASINs reworked en Paragon',
     'Herramienta / Proceso',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina agrega nueva hoja "2026" al Quip de rework. El equipo debe registrar ahi los detalles de ASINs reworked en la herramienta Paragon.',
     '[Slack | 19-Jan-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello Team! I have added other sheet named "2026" into the rework quip. Please fill in there details about reworked ASINs on Paragon tool. Thank you :slightly_smiling_face: (https://quip-amazon.com/ZrFkAtefGKu5/SA-GPSR-Proactive-and-SA-Rework#temp:C:YTbaa6b6e8c3c874794abc89c028)',
     'ASINs reworked en Paragon',
     'https://quip-amazon.com/ZrFkAtefGKu5/SA-GPSR-Proactive-and-SA-Rework#temp:C:YTbaa6b6e8c3c874794abc89c028',
     'GPSR Proactive Audits', '08-Sep-2026',
     'Quip de rework actualizado con sheet 2026'],

    ['022', '04-Nov-2025', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Uploading Volumes GPSR Proactive — Artificial Plants Warning',
     'Proceso / Volumen',
     '#ww-gpsr-appeals-teams',
     'Cristina sube volumenes para GPSR Proactive y advierte al equipo leer con cuidado las detail pages ya que se puede recibir alta cantidad de artificial plants.',
     '[Slack | 04-Nov-2025 | De: cibotarc | Canal: #ww-gpsr-appeals-teams]\n\nhello, I am uploading volumes for GPSR Proactive, please read carefully the detail pages as you may receive a high amount of artificial plants',
     'Artificial plants (alto volumen)', 'N/A',
     'GPSR Proactive Audits', '08-Sep-2026',
     'Alerta de volumen: artificial plants. Leer detail pages con cuidado'],
]

# Agregar filas al final del sheet
for i, row in enumerate(slack_rows):
    excel_row = last_row + 1 + i
    cat = row[6]
    color = {
        'Clasificacion GPSR':    'E8F4FD',
        'Herramienta / Proceso': 'FFF3E0',
        'Herramienta / Orcha':   'F3E5F5',
        'Proceso / SOP':         'E8F5E9',
        'Proceso / Herramienta': 'FFF9C4',
        'Proceso / Volumen':     'FCE4EC',
        'Referencia / Wiki':     'E0F2F1',
    }.get(cat, 'FFFFFF')
    row_fill = PatternFill('solid', fgColor=color)
    for col, val in enumerate(row, 1):
        c = ws.cell(row=excel_row, column=col, value=val)
        c.font = normal_font
        c.fill = row_fill
        c.border = border
        c.alignment = left_wrap
    ws.row_dimensions[excel_row].height = 90
    for col in [1, 3, 14]:
        ws.cell(row=excel_row, column=col).alignment = center_mid

# Actualizar autofilter para incluir nuevas filas
ws.auto_filter.ref = f'A3:{get_column_letter(15)}{ws.max_row}'

wb.save(path)
print(f'DONE - Agregados 9 registros Slack. Total filas de datos: {ws.max_row - 3}')
