import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

path = r'C:\Users\adrialob\Documents\Lighthouse Base de datos\GPSR_Updates_Cristina_Josan.xlsx'
wb = openpyxl.load_workbook(path)
ws = wb['GPSR Updates DB']

thin = Side(border_style='thin', color='CCCCCC')
border = Border(left=thin, right=thin, top=thin, bottom=thin)
normal_font = Font(name='Calibri', size=10)
left_wrap = Alignment(horizontal='left', vertical='top', wrap_text=True)
center_mid = Alignment(horizontal='center', vertical='center')

cat_colors = {
    'Clasificacion GPSR':    'E8F4FD',
    'Herramienta / Proceso': 'FFF3E0',
    'Proceso / SOP':         'E8F5E9',
    'Proceso / Herramienta': 'FFF9C4',
    'Proceso / Volumen':     'FCE4EC',
    'Referencia / Wiki':     'E0F2F1',
    'Herramienta / TIM+':    'EDE7F6',
    'DM / Clasificacion':    'FFF8E1',
}

last_row = ws.max_row

new_rows = [

    # --- CLASIFICACIONES DE PROCESO (canal) ---

    ['023', '13-Dec-2025', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Powder B0FQ1KBDWL — TP High Risk (CSC Scope)',
     'Clasificacion GPSR',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina informa al equipo que el producto B0FQ1KBDWL (powder) es TP High Risk porque cae bajo el scope de CSC. Indica que agregará el ejemplo al template CSC.',
     '[Slack | 13-Dec-2025 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello, team! for your information this product is considered as TP High Risk: https://www.amazon.fr/dp/B0FQ1KBDWL\nit\'s a powder that falls under the CSC scope\nhere is the explanation: https://issues.amazon.com/D343397965\nI will add the example to our CSC template doc',
     'B0FQ1KBDWL (amazon.fr) — powder',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1763446059930489 | SIM: https://issues.amazon.com/D343397965',
     'GPSR Proactive Audits', '08-Sep-2026',
     'Producto: polvo → CSC scope → TP HR. Se agrega a template CSC.'],

    ['024', '13-Dec-2025', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Zapatos Ortopédicos — TP High Risk (Medical Device)',
     'Clasificacion GPSR',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina comparte clarificación oficial de MD EU Ops: zapatos ortopédicos = Medical Device = TP High Risk SI tienen: claims médicos específicos (orthopedic/orthotic aceptado standalone, EXCEPTO high heel shoes) O símbolo MD / certificación / statement (CE NOT accepted) O vendedor certificado ortopédico.',
     '[Slack | 13-Dec-2025 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello team ! here is a clarification in regards to orthopedic shoes:\nHello,\nThank you for contacting MD EU Ops.\n\nThe orthopedic shoes do fall under Medical Shoes in MD Product Category Classification.\nTaking into account that orthopedic shoes are specially designed footwear for discomfort relief associated with many foot and ankle disorders, such as blisters, bunions, calluses and corns, hammer toes, plantar fasciitis, or heel spurs, they will be considered as Medical Devices if they are described with specific medical claims (orthopedic/orthotic accepted standalone, except for high heel shoes) OR if they have an MD symbol/ a certification / a statement (CE not accepted) OR if their seller is a reliable seller (Certified orthopedic shoes seller).\n\nthese have to be considered as TP High Risk, I will add it in our SA MD template as examples',
     'Orthopedic shoes — condiciones: claims médicos / MD symbol / vendedor certificado',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1766147915975649',
     'GPSR Proactive + SA', '08-Sep-2026',
     'Excepción: high heel shoes NO cuentan. CE NOT accepted como certificación.'],

    ['025', '22-Jan-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Regla Bundles — Solo Foods, Beverages, Living Organisms',
     'Clasificacion GPSR',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina aclara que la regla de bundles aplica ÚNICAMENTE para foods, beverages y living organisms. Referencia: GPSR scope Quip (latest updates incluidos).',
     '[Slack | 02-Apr-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello team, please look for the information available here https://quip-amazon.com/KJJYAyagKkkW/GPSR-scope#temp:C:NXZ3efb9b94650c44b6abbdc3a48\nespecially in regards to bundles\nthere are reflected the latest updates\n\nthe bundle rule has to be followed only in case of foods and beverages , living organisms',
     'Bundles — foods, beverages, living organisms',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1775127541740889 | Quip: https://quip-amazon.com/KJJYAyagKkkW/GPSR-scope#temp:C:NXZ3efb9b94650c44b6abbdc3a48',
     'GPSR Proactive + SA', '08-Sep-2026',
     'Regla critica: bundle rule NO aplica para productos generales, solo food/bev/living organisms.'],

    ['026', '22-Mar-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Atributo "item_classification" en Paragon — IGNORAR',
     'Proceso / Herramienta',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina informa que Paragon agregó nuevo atributo "item_classification" visible en la página. Instrucción: IGNORARLO. Verificar si un ASIN es variation parent NO es parte del proceso de Proactive Audits — solo de SA y SD.',
     '[Slack | 22-Mar-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nTeam, please be informed that the Paragon team has added a new attribute called "item_classification" to the visible display page in Paragon. This was likely introduced to provide visibility for other programs sharing the same 178 tenant. Please disregard the information under this attribute, as verifying whether an ASIN is a variation parent is not part of our Proactive Audits process, this is part only of SA and SD processes.',
     'N/A',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1777268469043409',
     'GPSR Proactive Audits', '08-Sep-2026',
     'IMPORTANTE: No confundir con proceso SA/SD. Solo ignorar el atributo en Proactive.'],

    ['027', '22-Mar-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'ASINs sin info en ningún MP — Sideline + Reportar',
     'Proceso / SOP',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cuando el equipo encuentre ASINs sin información en ningún Marketplace, deben: (1) sidelinear el ASIN, (2) enviar ejemplos a Cristina para cross-check con lista original. Probablemente esos ASINs se volvieron inválidos. Mientras tanto, decisión basada en imágenes.',
     '[Slack | 22-Mar-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello team, when facing ASINs with no info on any MP, please send me some examples, I will cross check with the initial list of uploaded ASINs, probably meanwhile those became invalid.\n\nplease sideline these ASINs\nmeanwhile, decision based on images\nmeanwhile I am working to exclude these ASINs',
     'ASINs invalidos / sin info en MPs',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1777267087273239',
     'GPSR Proactive Audits', '08-Sep-2026',
     'Accion: sideline + enviar URL a Cristina. Decision temporal: basada en imagenes.'],

    ['028', '19-Jan-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Priorización Paragon: Appeals > Proactive (comportamiento esperado)',
     'Proceso / SOP',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina confirma que es comportamiento esperado: cuando no hay casos de Seller Appeals (data act, EMSA), el sistema asigna casos de Proactive. Paragon tiene priorización configurada por el equipo técnico.',
     '[Slack | 19-Jan-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello Aleksandra ! it is the expected behavior as the Paragon team has set up prioritization for tasks. when there are no cases to be resolved on Seller Appeals (data act, EMSA) it is expected to receive cases for Proactive',
     'N/A',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1772690720272379',
     'GPSR Proactive + SA', '08-Sep-2026',
     'Confirma regla de priorizacion del sistema: SA (data act, EMSA) tiene prioridad sobre Proactive.'],

    ['029', '20-Jan-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Auto TIM+ — Mapeo de Status CCP con Actividades',
     'Herramienta / TIM+',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cambios en Auto TIM+ para reflejar el status CCP elegido en Paragon. Configuracion: Break → Break activity | Training → Skill Development Training | Meeting → Meetings-task related | Available → STOP actividad BSA/Other.',
     '[Slack | 20-Jan-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nHello, Team! there has been some changes made to the Auto Tim + to reflect the CCP status that is chosen from Paragon. The settings are the following:\n• Break status shall trigger Break TIM+ activity.\n• Training status shall trigger Skill Development Training activity.\n• Meeting status shall trigger Meetings- task related activity\n• Available status shall stop the above BSA/Other type activity.',
     'N/A',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1766471519866729',
     'GPSR Proactive + SA', '08-Sep-2026',
     'Update de herramienta operacional TIM+. Aplica a todos los asociados del canal.'],

    ['030', '20-Jan-2026', 'Slack', 'cibotarc', 'Josan, Cristina',
     'TP Medium/Low Risk — Ejemplo confirmado por Cristina',
     'Clasificacion GPSR',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina confirma que un ASIN discutido en el canal es TP Medium/Low Risk. Indica que lo agregará como ejemplo a la lista de exclusiones del FP POV.',
     '[Slack | 20-Jan-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello, yes agree with TP Medium/Low Risk, let me add it as an example into our exclusion list of FPs POV',
     'PENDING - ASIN especifico no identificado en el mensaje',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1768907323784139',
     'GPSR Proactive Audits', '08-Sep-2026',
     'PENDING: ASIN especifico no visible en el mensaje. Cristina lo agrego al FP POV exclusion list.'],

    ['031', '19-Dec-2025', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Paragon — No usar old versions de POVs',
     'Referencia / Wiki',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina aclara que NO se siguen versiones antiguas de los POVs. La referencia actual es RISC_GP_GPSR_EMSA. Seccion a usar: "downstream" sections.',
     '[Slack | 29-Jul-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nhello, we do not follow the old versions of POVs\n"downstream" sections\nhttps://w.amazon.com/bin/view/RISC_GP_GPSR_EMSA\nplease re-check the information here and let me know if there is no guidance on this',
     'N/A',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1785320110687799 | Wiki: https://w.amazon.com/bin/view/RISC_GP_GPSR_EMSA',
     'GPSR Proactive + SA', '08-Sep-2026',
     'Regla: siempre usar version actual de POVs. Solo usar secciones "downstream" en wikis de categoria GP.'],

    ['032', '19-Dec-2025', 'Slack', 'cibotarc', 'Josan, Cristina',
     'Clasificacion TP High Risk — Segun definicion general CPR',
     'Clasificacion GPSR',
     '#ww-gpsr-appeals-proactive-audits-team',
     'Cristina da guidance: si un ASIN cae bajo la definicion general de CPR segun el decision tree, clasificar como TP High Risk. Adicionalmente indica enviar wiki links donde se da decision incorrecta para corregirlos.',
     '[Slack | 29-Jul-2026 | De: cibotarc | Canal: #ww-gpsr-appeals-proactive-audits-team]\n\nas per general definition it falls under CPR, so classify it please with TP High Risk, also please send me the Wiki links where wrong decision is given, for me to correct it\neither dm or here',
     'PENDING - ASIN especifico del contexto no identificado',
     'https://amzn-wwc.slack.com/archives/C09LYUFDQUV/p1785320738304529',
     'GPSR Proactive + SA', '08-Sep-2026',
     'PENDING: falta contexto del ASIN especifico. Regla aplicada: definicion general CPR = TP HR.'],

    # --- DM CON ADRIALOB ---

    ['033', '~Abr-2026', 'Slack DM', 'cibotarc', 'Josan, Cristina',
     'DM — Roofing Cover: TP MR/LR (a menos que sea DPM para construccion)',
     'DM / Clasificacion',
     'DM: cibotarc → adrialob',
     'Clasificacion de roofing cover (plastic sheet): TP Medium/Low Risk si es solo cover. EXCEPCION: si se vende como DPM (Damp Proof Membrane) para construccion → CPR.',
     '[Slack DM | ~Abr-2026 | De: cibotarc → adrialob]\n\nin this case it is just the cover, so TP Medium/Low Risk. Only if sold as DPM for construction → CPR',
     'Roofing cover / plastic sheet',
     'PENDING - permalink DM no recuperable via search',
     'GPSR Proactive + SA', '08-Sep-2026',
     'PENDING permalink. Clasificacion: cover simple = TP MR/LR. DPM construccion = CPR.'],

    ['034', '~Abr-2026', 'Slack DM', 'cibotarc', 'Josan, Cristina',
     'DM — Cat Litter: TP MR/LR (no propósito de dispersar olor)',
     'DM / Clasificacion',
     'DM: cibotarc → adrialob',
     'Cat litter es TP Medium/Low Risk porque no tiene el propósito de dispersar olor en el aire.',
     '[Slack DM | ~Abr-2026 | De: cibotarc → adrialob]\n\nlitter does not have the purpose of spreading the smell',
     'Cat litter',
     'PENDING - permalink DM no recuperable via search',
     'GPSR Proactive + SA', '08-Sep-2026',
     'PENDING permalink. Logica: litter absorbe olor, no lo dispersa → no CPR → TP MR/LR.'],

    ['035', '~Abr-2026', 'Slack DM', 'cibotarc', 'Josan, Cristina',
     'DM — Dog Jacket: TP MR/LR (no PPE, PPE solo protege humanos)',
     'DM / Clasificacion',
     'DM: cibotarc → adrialob',
     'Dog jacket es TP Medium/Low Risk. No puede considerarse PPE porque solo los productos que protegen humanos califican como PPE.',
     '[Slack DM | ~Abr-2026 | De: cibotarc → adrialob]\n\njacket for dogs are TP MR/LR — these cannot be considered as PPE, only products that protect humans are PPE',
     'Dog jacket / ropa para perros',
     'PENDING - permalink DM no recuperable via search',
     'GPSR Proactive + SA', '08-Sep-2026',
     'PENDING permalink. Regla PPE: SOLO productos que protegen humanos = PPE.'],

    ['036', '~Abr-2026', 'Slack DM', 'cibotarc', 'Josan, Cristina',
     'DM — BMVD Bundle: Tomar el tipo de riesgo mas alto del bundle',
     'DM / Clasificacion',
     'DM: cibotarc → adrialob',
     'Para bundles que incluyen BMVD (Books/Music/Video/DVD): aplicar la regla de tomar el tipo de riesgo más alto presente en el bundle.',
     '[Slack DM | ~Abr-2026 | De: cibotarc → adrialob]\n\nrule says that we take the highest type of Risk in case of BMVD Products',
     'BMVD bundle (Books/Music/Video/DVD)',
     'PENDING - permalink DM no recuperable via search',
     'GPSR Proactive + SA', '08-Sep-2026',
     'PENDING permalink. Regla BMVD: highest risk del bundle. Complementa regla general de bundles (ID 025).'],
]

for i, row in enumerate(new_rows):
    excel_row = last_row + 1 + i
    cat = row[6]
    color = {
        'Clasificacion GPSR':    'E8F4FD',
        'Herramienta / Proceso': 'FFF3E0',
        'Proceso / SOP':         'E8F5E9',
        'Proceso / Herramienta': 'FFF9C4',
        'Proceso / Volumen':     'FCE4EC',
        'Referencia / Wiki':     'E0F2F1',
        'Herramienta / TIM+':    'EDE7F6',
        'DM / Clasificacion':    'FFF8E1',
    }.get(cat, 'FFFFFF')
    row_fill = PatternFill('solid', fgColor=color)
    for col, val in enumerate(row, 1):
        c = ws.cell(row=excel_row, column=col, value=val)
        c.font = normal_font
        c.fill = row_fill
        c.border = border
        c.alignment = left_wrap
    ws.row_dimensions[excel_row].height = 95
    for col in [1, 3, 14]:
        ws.cell(row=excel_row, column=col).alignment = center_mid

ws.auto_filter.ref = f'A3:{get_column_letter(15)}{ws.max_row}'

wb.save(path)
print(f'DONE - Agregados {len(new_rows)} registros nuevos. Total filas de datos: {ws.max_row - 3}')
