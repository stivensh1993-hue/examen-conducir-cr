# -*- coding: utf-8 -*-
"""
Genera assets/manual-via-libre-cr.pdf: manual resumen descargable,
con texto redactado de forma independiente al contenido del sitio web
(mismos datos verificados, distinta redacción), iconografía propia
dibujada con reportlab.graphics (sin usar imágenes de terceros),
y preguntas de repaso con una clave de respuestas al final.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    Flowable, HRFlowable, KeepTogether
)
from reportlab.graphics.shapes import Drawing, Circle, Polygon, Rect, Line, String, Group
from reportlab.graphics import renderPDF

# ---------------------------------------------------------------- palette
ASPHALT = colors.HexColor("#1C1F22")
INK = colors.HexColor("#26292d")
MUTED = colors.HexColor("#6b7178")
YELLOW = colors.HexColor("#C79A00")   # deeper gold for print contrast on white
YELLOW_BG = colors.HexColor("#FCEFC7")
RED = colors.HexColor("#C0392B")
GREEN = colors.HexColor("#2F8F5D")
PAPER_GRAY = colors.HexColor("#F4F4F1")
LINE_GRAY = colors.HexColor("#DADAD5")

# ---------------------------------------------------------------- styles
styles = getSampleStyleSheet()

cover_title = ParagraphStyle("CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold",
                              fontSize=34, leading=38, textColor=ASPHALT, alignment=TA_LEFT, spaceAfter=6)
cover_sub = ParagraphStyle("CoverSub", parent=styles["Normal"], fontName="Helvetica",
                            fontSize=13.5, leading=18, textColor=INK, alignment=TA_LEFT, spaceAfter=4)
cover_note = ParagraphStyle("CoverNote", parent=styles["Normal"], fontName="Helvetica-Oblique",
                             fontSize=9, leading=13, textColor=MUTED, alignment=TA_LEFT)
index_item = ParagraphStyle("IndexItem", parent=styles["Normal"], fontName="Helvetica-Bold",
                             fontSize=12.5, leading=20, textColor=INK)

chapter_kicker = ParagraphStyle("ChapterKicker", parent=styles["Normal"], fontName="Helvetica-Bold",
                                 fontSize=10, leading=12, textColor=YELLOW, spaceAfter=2)
chapter_title = ParagraphStyle("ChapterTitle", parent=styles["Title"], fontName="Helvetica-Bold",
                                fontSize=21, leading=25, textColor=ASPHALT, alignment=TA_LEFT, spaceAfter=10)
section_head = ParagraphStyle("SectionHead", parent=styles["Heading2"], fontName="Helvetica-Bold",
                               fontSize=12, leading=15, textColor=RED, spaceBefore=12, spaceAfter=4)
body = ParagraphStyle("Body", parent=styles["Normal"], fontName="Helvetica",
                       fontSize=10, leading=15, textColor=INK, spaceAfter=6, alignment=TA_LEFT)
bullet = ParagraphStyle("Bullet", parent=body, leftIndent=12, spaceAfter=3)
fact_box_head = ParagraphStyle("FactHead", parent=styles["Normal"], fontName="Helvetica-Bold",
                                fontSize=10, leading=13, textColor=ASPHALT, spaceAfter=4)
question_style = ParagraphStyle("Question", parent=body, fontName="Helvetica-Bold", spaceAfter=2)
option_style = ParagraphStyle("Option", parent=body, leftIndent=14, spaceAfter=1, fontSize=9.5)
answer_style = ParagraphStyle("Answer", parent=body, fontSize=9.5, leading=14)
footer_style = ParagraphStyle("Footer", parent=styles["Normal"], fontSize=8, textColor=MUTED, alignment=TA_CENTER)


class DrawingFlowable(Flowable):
    """Wrap a reportlab.graphics Drawing so it can be placed in a Platypus story."""
    def __init__(self, drawing, hAlign="LEFT"):
        Flowable.__init__(self)
        self.drawing = drawing
        self.width = drawing.width
        self.height = drawing.height
        self.hAlign = hAlign

    def wrap(self, availWidth, availHeight):
        return self.width, self.height

    def draw(self):
        renderPDF.draw(self.drawing, self.canv, 0, 0)


# ---------------------------------------------------------------- icons
def icon_license(size=60):
    d = Drawing(size, size)
    d.add(Rect(2, 18, 56, 30, rx=5, ry=5, fillColor=colors.white, strokeColor=ASPHALT, strokeWidth=1.6))
    d.add(Circle(16, 33, 8, fillColor=None, strokeColor=YELLOW, strokeWidth=1.8))
    d.add(Line(30, 40, 52, 40, strokeColor=MUTED, strokeWidth=2))
    d.add(Line(30, 33, 52, 33, strokeColor=MUTED, strokeWidth=2))
    d.add(Line(30, 26, 46, 26, strokeColor=MUTED, strokeWidth=2))
    return d


def icon_stop(size=60):
    d = Drawing(size, size)
    pts = []
    cx, cy, r = size / 2, size / 2, size / 2 - 4
    import math
    for i in range(8):
        ang = math.pi / 8 + i * math.pi / 4
        pts += [cx + r * math.cos(ang), cy + r * math.sin(ang)]
    d.add(Polygon(pts, fillColor=RED, strokeColor=colors.white, strokeWidth=1.5))
    d.add(String(cx, cy - 4, "ALTO", fontName="Helvetica-Bold", fontSize=8, fillColor=colors.white, textAnchor="middle"))
    return d


def icon_gauge(size=60):
    d = Drawing(size, size)
    d.add(Circle(size / 2, size / 2 - 4, size / 2 - 6, fillColor=None, strokeColor=LINE_GRAY, strokeWidth=6))
    d.add(Line(size / 2, size / 2 - 4, size / 2 + 14, size / 2 + 12, strokeColor=YELLOW, strokeWidth=3))
    d.add(Circle(size / 2, size / 2 - 4, 3, fillColor=ASPHALT))
    return d


def icon_seatbelt(size=60):
    d = Drawing(size, size)
    d.add(Rect(4, 4, size - 8, size - 8, rx=10, ry=10, fillColor=colors.white, strokeColor=GREEN, strokeWidth=1.8))
    d.add(Line(16, size - 12, size - 20, 12, strokeColor=GREEN, strokeWidth=5))
    d.add(Rect(size - 30, 16, 16, 11, rx=2, ry=2, fillColor=GREEN))
    return d


def icon_roundabout(size=60):
    d = Drawing(size, size)
    d.add(Circle(size / 2, size / 2, size / 2 - 6, fillColor=None, strokeColor=YELLOW, strokeWidth=6))
    d.add(Circle(size / 2, size / 2, 8, fillColor=PAPER_GRAY, strokeColor=ASPHALT, strokeWidth=1))
    return d


def icon_law(size=60):
    d = Drawing(size, size)
    d.add(Line(size / 2, 6, size / 2, size - 10, strokeColor=MUTED, strokeWidth=3))
    d.add(Line(10, size - 10, size - 10, size - 10, strokeColor=MUTED, strokeWidth=3))
    d.add(Circle(16, size / 2, 8, fillColor=None, strokeColor=MUTED, strokeWidth=2))
    d.add(Circle(size - 16, size / 2, 8, fillColor=None, strokeColor=MUTED, strokeWidth=2))
    d.add(Rect(size / 2 - 14, 2, 28, 6, rx=2, ry=2, fillColor=MUTED))
    return d


CHAPTER_ICON = {
    1: icon_license, 2: icon_stop, 3: icon_gauge,
    4: icon_roundabout, 5: icon_seatbelt, 6: icon_law,
}

# ---------------------------------------------------------------- content
CHAPTERS = [
    {
        "num": 1,
        "title": "El conductor, la vía y los documentos",
        "paragraphs": [
            "La categoría de licencia depende del vehículo que vayas a manejar. Las motocicletas usan las "
            "categorías A1, A2 y A3 según el cilindraje del motor. Los vehículos particulares livianos usan "
            "la B1, que cubre hasta 4.000 kg de peso bruto y ya no habilita ningún tipo de motocicleta. Las "
            "categorías profesionales, de B2 en adelante, exigen exámenes médicos más estrictos y se renuevan "
            "cada dos años como máximo. El transporte remunerado de personas usa la categoría D, y los vehículos "
            "articulados, la E.",
            "Además de la licencia, siempre hay que portar la cédula de identidad. El vehículo, por su lado, "
            "necesita el marchamo y la Revisión Técnica Vehicular (RTV) vigentes. Para tramitar cualquier "
            "categoría de licencia también se exige un dictamen médico digital, con una validez de 180 días.",
            "Desde el 2 de marzo de 2026 el examen teórico cambió de formato: ahora existe una prueba específica "
            "para motocicletas (clase A) y otra distinta para automóviles (clase B), cada una basada en su "
            "propio manual. Conviene confirmar cuál manual corresponde antes de ponerse a estudiar.",
        ],
        "facts": [
            "B1: vehículos particulares livianos, hasta 4.000 kg, no incluye motocicletas.",
            "A1: se puede tramitar desde los 16 años, con autorización de los padres.",
            "Licencias profesionales (B2+): vigencia máxima de 2 años.",
            "Documentos obligatorios: licencia + cédula + marchamo + RTV al día.",
        ],
        "review": [
            {"q": "¿Qué categoría cubre los vehículos particulares livianos hasta 4.000 kg?",
             "options": ["A1", "B1", "D1", "C2"], "answer": 1},
            {"q": "¿Cuál es la vigencia del dictamen médico para trámites de licencia?",
             "options": ["30 días", "90 días", "180 días", "1 año"], "answer": 2},
            {"q": "¿Desde cuándo rige el examen teórico diferenciado por tipo de vehículo?",
             "options": ["Enero de 2025", "Marzo de 2026", "Diciembre de 2026", "Nunca se diferenció"], "answer": 1},
        ],
    },
    {
        "num": 2,
        "title": "Señales de tránsito",
        "paragraphs": [
            "Las señales viales se agrupan en tres familias. Las reglamentarias —círculos u octógonos, "
            "generalmente en blanco y rojo— imponen una orden directa: alto, ceda el paso, prohibido adelantar, "
            "límite de velocidad. Las preventivas —rombos de fondo amarillo— anticipan una condición del camino, "
            "como una curva o un cruce escolar, para que el conductor ajuste la velocidad con tiempo. Las "
            "informativas —rectángulos, generalmente azules o verdes— orientan sobre destinos, distancias y "
            "servicios.",
            "En los semáforos, el rojo exige una detención total antes de la línea de alto. El amarillo fijo "
            "avisa que el rojo está por llegar, así que no hay que acelerar para cruzar. El amarillo intermitente "
            "permite avanzar, pero con precaución. Si el semáforo está apagado o averiado, la intersección debe "
            "tratarse como si tuviera señal de alto en las cuatro direcciones.",
            "Los límites de velocidad vigentes (Artículo 98 de la Ley de Tránsito N.° 9078), cuando no hay una "
            "señal específica, son: 60 km/h como máximo general, 50 km/h como mínimo en autopista, 50 km/h en "
            "zona urbana de alta densidad poblacional, y 25 km/h en zonas escolares u hospitalarias.",
        ],
        "facts": [
            "Reglamentarias = obligan/prohíben. Preventivas = advierten. Informativas = orientan.",
            "Sin señal específica: máximo general 60 km/h.",
            "Autopista: mínimo 50 km/h. Zona urbana densa: máximo 50 km/h.",
            "Zona escolar / hospitalaria: máximo 25 km/h.",
        ],
        "review": [
            {"q": "¿Qué forma tienen las señales preventivas?",
             "options": ["Octágono", "Rombo", "Rectángulo", "Círculo"], "answer": 1},
            {"q": "En zona urbana de alta densidad, sin señal específica, ¿cuál es el límite?",
             "options": ["25 km/h", "40 km/h", "50 km/h", "60 km/h"], "answer": 2},
            {"q": "¿Cómo debe tratarse una intersección con semáforo apagado?",
             "options": ["Sin ninguna regla especial", "Como si tuviera alto en todas las direcciones",
                         "Solo se detiene el primero en llegar", "No se puede cruzar"], "answer": 1},
        ],
    },
    {
        "num": 3,
        "title": "El vehículo",
        "paragraphs": [
            "El velocímetro indica la velocidad del vehículo; el tacómetro, las revoluciones del motor (RPM). "
            "Las luces testigo del tablero —motor, batería, aceite, frenos, ABS— avisan sobre el estado de un "
            "sistema del vehículo. Si una se enciende mientras se conduce, lo prudente es detenerse en un lugar "
            "seguro y revisar antes de continuar.",
            "En cuanto a iluminación: las luces bajas son para uso normal, de noche o con lluvia. Las altas solo "
            "deben usarse en vías oscuras sin vehículos de frente ni detrás, y hay que bajarlas de inmediato al "
            "cruzarse con otro vehículo. Las direccionales anuncian con anticipación un giro o cambio de carril. "
            "Las luces de emergencia se reservan para cuando el vehículo está detenido o representa un peligro, "
            "no para circular.",
            "La banda de rodamiento de las llantas permite evacuar el agua del pavimento y mantener la "
            "adherencia; cuando está muy desgastada, el riesgo de derrape aumenta, sobre todo con lluvia. "
            "Revisar periódicamente presión de llantas, niveles de aceite y frenos es mantenimiento preventivo; "
            "reparar una falla que ya ocurrió es mantenimiento correctivo.",
        ],
        "facts": [
            "Velocímetro = velocidad. Tacómetro = RPM del motor.",
            "Luces altas: solo sin vehículos cerca; bajar al cruzarse con otro.",
            "Banda de rodamiento desgastada = más riesgo de derrape con lluvia.",
            "Mantenimiento preventivo anticipa fallas; el correctivo las repara.",
        ],
        "review": [
            {"q": "¿Qué mide el tacómetro?",
             "options": ["La velocidad", "Las RPM del motor", "La temperatura", "La presión de llantas"], "answer": 1},
            {"q": "¿Cuándo hay que bajar las luces altas?",
             "options": ["Nunca", "Al cruzarse con otro vehículo", "Solo de día", "En cualquier curva"], "answer": 1},
            {"q": "Revisar llantas y frenos antes de que fallen es un ejemplo de:",
             "options": ["Mantenimiento correctivo", "Mantenimiento preventivo",
                         "Un trámite opcional sin importancia", "Un requisito solo para buses"], "answer": 1},
        ],
    },
    {
        "num": 4,
        "title": "Técnica de conducción",
        "paragraphs": [
            "Adelantar está prohibido en curvas, intersecciones, puentes, túneles, sobre el espaldón y donde "
            "haya una línea de barrera continua entre carriles. Cuando sí es posible, hay que contar con "
            "visibilidad completa, espacio suficiente para volver al carril y señalizar con la direccional con "
            "anticipación.",
            "La distancia de seguimiento respecto al vehículo de adelante debe permitir frenar a tiempo —una "
            "referencia habitual son 2 a 3 segundos de separación— y debe aumentarse con lluvia o poca "
            "visibilidad, porque la distancia de frenado también crece.",
            "En una rotonda, quien ya está circulando dentro tiene prioridad sobre quien está ingresando. En una "
            "intersección sin señalización clara, lo correcto es reducir la velocidad y ceder el paso según "
            "corresponda; si hay señal de alto en las cuatro direcciones, tiene prioridad quien llegó primero. "
            "Antes de dar reversa siempre hay que verificar el entorno y los puntos ciegos.",
        ],
        "facts": [
            "Prohibido adelantar: curvas, intersecciones, puentes, túneles, espaldón.",
            "Distancia de seguimiento recomendada: 2 a 3 segundos, más en lluvia.",
            "En rotonda: prioridad para quien ya circula adentro.",
            "Antes de dar reversa: verificar entorno y puntos ciegos.",
        ],
        "review": [
            {"q": "En una rotonda, ¿quién tiene prioridad?",
             "options": ["Quien ingresa", "Quien ya circula dentro", "El vehículo más grande",
                         "Nadie tiene prioridad"], "answer": 1},
            {"q": "¿Dónde está prohibido adelantar?",
             "options": ["En una recta despejada", "En una intersección",
                         "En un carril de adelantamiento señalizado", "En autopista"], "answer": 1},
            {"q": "¿Qué se debe hacer antes de dar reversa?",
             "options": ["Acelerar rápido", "Verificar el entorno y los puntos ciegos",
                         "Encender las luces altas", "Tocar el claxon sin mirar"], "answer": 1},
        ],
    },
    {
        "num": 5,
        "title": "Seguridad vial",
        "paragraphs": [
            "Para un conductor particular, una concentración de alcohol en sangre superior a 0,50 g/l (hasta "
            "0,75 g/l) ya se sanciona como infracción categoría A, con una multa de ₡280.000. Para conductores "
            "novatos —licencia con menos de tres años— o profesionales, el límite es más estricto: desde 0,20 "
            "g/l. Superar los 0,75 g/l constituye, para cualquier conductor, un delito penal de conducción "
            "temeraria, con prisión de uno a tres años e inhabilitación de dos a cuatro años. Negarse a la "
            "prueba de alcoholemia se sanciona igual que un resultado positivo.",
            "El cinturón de seguridad es obligatorio para todos los ocupantes, incluidos los asientos traseros; "
            "los menores de edad necesitan además un dispositivo de retención infantil adecuado a su tamaño. "
            "Usar el celular, comer o manipular el radio mientras se conduce reduce el tiempo de reacción.",
            "Ante un accidente: poner el vehículo a salvo, señalizar si es seguro hacerlo y llamar al 911. A una "
            "persona con heridas graves no se le debe mover, salvo peligro inminente. En un accidente menor sin "
            "heridos, hay que intercambiar datos personales, de licencia, seguro y del vehículo.",
        ],
        "facts": [
            "Conductor particular: infracción categoría A desde 0,50 g/l de alcohol en sangre.",
            "Novato / profesional: límite más estricto, desde 0,20 g/l.",
            "Delito penal (conducción temeraria): superior a 0,75 g/l.",
            "Emergencias: 911. Cinturón obligatorio para todos los ocupantes.",
        ],
        "review": [
            {"q": "Para un conductor particular, ¿desde qué nivel de alcohol es infracción categoría A?",
             "options": ["0,10 g/l", "0,20 g/l", "0,50 g/l", "1,00 g/l"], "answer": 2},
            {"q": "¿A qué número se llama ante un accidente con heridos?",
             "options": ["911", "800", "111", "922"], "answer": 0},
            {"q": "¿A partir de qué nivel de alcohol puede haber delito penal, para cualquier conductor?",
             "options": ["0,10 g/l", "Superior a 0,75 g/l", "Nunca es delito", "Solo si hay accidente"], "answer": 1},
        ],
    },
    {
        "num": 6,
        "title": "Ley, infracciones y sistema de puntos",
        "paragraphs": [
            "Las infracciones de tránsito se agrupan en categorías, de la A (más grave) a la E (más leve). La "
            "categoría A incluye, por ejemplo, conducir sobre el límite de alcohol permitido o superar los 120 "
            "km/h. Las multas van, aproximadamente, desde ₡23.000 hasta más de ₡347.000, según la gravedad.",
            "Cada infracción resta puntos de la licencia según su categoría. Al llegar a 12 puntos, la licencia "
            "queda suspendida por un año; la reincidencia después de esa suspensión puede derivar en sanciones "
            "mayores. Una boleta que se considere injusta puede impugnarse por escrito ante el COSEVI, dentro de "
            "los 10 días hábiles posteriores a su emisión.",
            "El examen teórico consta de 40 preguntas, y se necesita un mínimo de 70% (28 correctas) para "
            "aprobar. Si se reprueba, hay que esperar al menos 20 días hábiles para volver a matricular la "
            "prueba. El COSEVI, dependencia del MOPT, administra tanto la educación vial como el sistema de "
            "puntos.",
        ],
        "facts": [
            "Infracciones: categoría A (más grave) a categoría E (más leve).",
            "12 puntos acumulados = suspensión de la licencia por 1 año.",
            "Impugnación de boleta: 10 días hábiles ante el COSEVI.",
            "Examen teórico: 40 preguntas, mínimo 70% (28 correctas) para aprobar.",
        ],
        "review": [
            {"q": "¿Cuántos puntos provocan la suspensión de la licencia por un año?",
             "options": ["6", "8", "12", "20"], "answer": 2},
            {"q": "¿Qué porcentaje mínimo se necesita para aprobar el examen teórico?",
             "options": ["50%", "60%", "70%", "80%"], "answer": 2},
            {"q": "¿Cuántos días hábiles hay que esperar para repetir el examen si se reprueba?",
             "options": ["5 días", "10 días", "20 días", "30 días"], "answer": 2},
        ],
    },
]


def build_pdf(path):
    doc = SimpleDocTemplate(
        path, pagesize=letter,
        leftMargin=0.85 * inch, rightMargin=0.85 * inch,
        topMargin=0.8 * inch, bottomMargin=0.8 * inch,
        title="Vía Libre CR — Manual resumen",
        author="Vía Libre CR",
    )
    story = []

    # ---------------- Cover ----------------
    story.append(Spacer(1, 0.4 * inch))
    story.append(HRFlowable(width="100%", thickness=3, color=YELLOW, spaceAfter=18))
    story.append(Paragraph("VÍA LIBRE CR", cover_title))
    story.append(Paragraph("Manual resumen para el examen teórico de conducir en Costa Rica",
                            ParagraphStyle("sub1", parent=cover_sub, fontName="Helvetica-Bold", fontSize=15)))
    story.append(Spacer(1, 8))
    story.append(Paragraph(
        "Un repaso condensado de los 6 capítulos del temario del Manual del Conductor COSEVI/MOPT: "
        "licencias y documentos, señales de tránsito, el vehículo, técnica de conducción, seguridad vial, "
        "y el marco legal con el sistema de puntos. Incluye preguntas de repaso por capítulo y una clave de "
        "respuestas al final.", cover_sub))
    story.append(Spacer(1, 22))

    idx_data = [[Paragraph(f"{c['num']:02d}", ParagraphStyle("n", parent=index_item, textColor=YELLOW, fontSize=16)),
                 Paragraph(c["title"], index_item)] for c in CHAPTERS]
    idx_table = Table(idx_data, colWidths=[0.5 * inch, 5.3 * inch])
    idx_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -2), 0.5, LINE_GRAY),
    ]))
    story.append(idx_table)
    story.append(Spacer(1, 30))
    story.append(HRFlowable(width="100%", thickness=0.75, color=LINE_GRAY, spaceAfter=8))
    story.append(Paragraph(
        "Este es un material de estudio independiente, de elaboración propia, pensado como apoyo para repasar "
        "antes del examen teórico. No es un documento oficial del MOPT ni del COSEVI, y no sustituye el Manual "
        "del Conductor vigente. Verificá siempre la información contra los canales oficiales de educación vial "
        "(educacionvial.go.cr) antes de tu examen.", cover_note))

    story.append(PageBreak())

    # ---------------- Chapters ----------------
    for c in CHAPTERS:
        icon_fn = CHAPTER_ICON[c["num"]]
        header_table = Table(
            [[DrawingFlowable(icon_fn(46)),
              Paragraph(f"CAPÍTULO {c['num']:02d}", chapter_kicker)]],
            colWidths=[0.65 * inch, 5.1 * inch],
        )
        header_table.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
        story.append(header_table)
        story.append(Paragraph(c["title"], chapter_title))
        story.append(HRFlowable(width="100%", thickness=2, color=YELLOW, spaceAfter=10))

        for p in c["paragraphs"]:
            story.append(Paragraph(p, body))

        story.append(Spacer(1, 6))
        fact_rows = [[Paragraph("DATOS CLAVE", fact_box_head)]]
        for f in c["facts"]:
            fact_rows.append([Paragraph(f"•  {f}", bullet)])
        fact_table = Table(fact_rows, colWidths=[6.0 * inch])
        fact_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), PAPER_GRAY),
            ("BOX", (0, 0), (-1, -1), 0.75, LINE_GRAY),
            ("LEFTPADDING", (0, 0), (-1, -1), 12),
            ("RIGHTPADDING", (0, 0), (-1, -1), 12),
            ("TOPPADDING", (0, 0), (-1, 0), 10),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 10),
        ]))
        story.append(fact_table)
        story.append(Spacer(1, 10))

        story.append(Paragraph("PREGUNTAS DE REPASO", section_head))
        letters = ["a", "b", "c", "d"]
        for qi, q in enumerate(c["review"], start=1):
            story.append(Paragraph(f"{qi}. {q['q']}", question_style))
            opt_line = "&nbsp;&nbsp;&nbsp;&nbsp;".join(
                f"{letters[i]}) {opt}" for i, opt in enumerate(q["options"])
            )
            story.append(Paragraph(opt_line, option_style))
            story.append(Spacer(1, 4))

        story.append(PageBreak())

    # ---------------- Answer key ----------------
    story.append(Paragraph("Clave de respuestas", chapter_title))
    story.append(HRFlowable(width="100%", thickness=2, color=YELLOW, spaceAfter=14))
    letters = ["a", "b", "c", "d"]
    for c in CHAPTERS:
        story.append(Paragraph(f"Capítulo {c['num']} — {c['title']}",
                                ParagraphStyle("ak", parent=fact_box_head, fontSize=11, spaceBefore=10)))
        lines = []
        for qi, q in enumerate(c["review"], start=1):
            correct_letter = letters[q["answer"]]
            correct_text = q["options"][q["answer"]]
            lines.append(f"{qi}. {correct_letter}) {correct_text}")
        story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;".join(lines), answer_style))

    story.append(Spacer(1, 24))
    story.append(HRFlowable(width="100%", thickness=0.75, color=LINE_GRAY, spaceAfter=8))
    story.append(Paragraph(
        "Vía Libre CR — material de estudio independiente. No es un producto oficial del MOPT ni del COSEVI. "
        "Última verificación de datos: 2026.", footer_style))

    doc.build(story)


if __name__ == "__main__":
    build_pdf("/home/claude/examen-conducir-cr/assets/manual-via-libre-cr.pdf")
    print("PDF generado correctamente.")
