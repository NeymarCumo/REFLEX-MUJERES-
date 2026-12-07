"""Contenido verificado de la página.

Cada dato apunta a su fuente oficial (ver FUENTES). Fecha de verificación: 2 de diciembre de 2026.
Antes de publicar una actualización, confirma que las cifras no hayan cambiado en la fuente original.
"""

FECHA_REVISION = "2 de diciembre de 2026"

# ---------------------------------------------------------------------------
# IMÁGENES
# Coloca tus imágenes en assets/img/ y cambia aquí el nombre del archivo
# (por ejemplo "/img/portada.jpg"). Tamaños recomendados entre paréntesis.
# ---------------------------------------------------------------------------
IMAGENES = {
    "portada": {"src": "/img/portada.svg", "alt": "Mujeres caminando juntas en una manifestación"},  # 1200 x 1400, vertical
    "derechos": {"src": "/img/derechos.svg", "alt": "Mujer leyendo la Constitución"},  # 1200 x 800
    "historia": {"src": "/img/historia.svg", "alt": "Mujeres en una manifestación histórica"},  # 2000 x 900, panorámica
    "ayuda": {"src": "/img/ayuda.svg", "alt": "Dos mujeres conversando y apoyándose"},  # 1200 x 900
}

FUENTES = {
    "endireh": ("INEGI", "Encuesta Nacional sobre la Dinámica de las Relaciones en los Hogares (ENDIREH) 2021, resultados nacionales (publicada en agosto de 2022)", "https://www.inegi.org.mx/programas/endireh/2021/"),
    "enoe": ("INEGI", "Encuesta Nacional de Ocupación y Empleo (ENOE), indicadores de diciembre de 2025", "https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/iooe/IOE2026_01.pdf"),
    "tnrh": ("INEGI", "Cuenta Satélite del Trabajo No Remunerado de los Hogares de México 2024 (comunicado 148/25, 25 de noviembre de 2025)", "https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/tnrh/CSTNRHM2024_CP.pdf"),
    "sesnsp": ("SESNSP", "Secretariado Ejecutivo del Sistema Nacional de Seguridad Pública, incidencia delictiva y víctimas del fuero común", "https://www.gob.mx/sesnsp/acciones-y-programas/incidencia-delictiva-299891"),
    "semujeres": ("Secretaría de las Mujeres", "Gobierno de México, Línea de las Mujeres 079 opción 1 y programas", "https://www.gob.mx/mujeres"),
    "dof2024": ("Diario Oficial de la Federación", "Reforma constitucional en materia de igualdad sustantiva (arts. 4, 21, 41, 73, 116, 122 y 123), 15 de noviembre de 2024", "https://dof.gob.mx/nota_detalle.php?codigo=5743185&fecha=15/11/2024"),
    "paridad": ("Diario Oficial de la Federación", "Reforma constitucional “Paridad en todo” (arts. 2, 4, 35, 41, 52, 53, 56, 94 y 115), 6 de junio de 2019", "https://www.scjn.gob.mx/sites/default/files/cpeum/decretos_reformas/2019-09/06062019.pdf"),
    "cpeum": ("Cámara de Diputados", "Constitución Política de los Estados Unidos Mexicanos, texto vigente", "https://www.diputados.gob.mx/LeyesBiblio/pdf/CPEUM.pdf"),
    "lgamvlv": ("Cámara de Diputados", "Ley General de Acceso de las Mujeres a una Vida Libre de Violencia, texto vigente", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGAMVLV.pdf"),
    "lgimh": ("Cámara de Diputados", "Ley General para la Igualdad entre Mujeres y Hombres, texto vigente", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LGIMH.pdf"),
    "lft": ("Cámara de Diputados", "Ley Federal del Trabajo, texto vigente", "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf"),
    "scjn2023": ("Suprema Corte de Justicia de la Nación", "Comunicado 314/2023, Amparo en revisión 267/2023 (Código Penal Federal y aborto), 6 de septiembre de 2023", "https://www.internet2.scjn.gob.mx/red2/comunicados/comunicado.asp?id=7504"),
    "tratados": ("Suprema Corte de Justicia de la Nación", "Tratados internacionales de los que México es parte en materia de derechos de las mujeres", "https://www.scjn.gob.mx/tratados-internacionales/caracter-especial/mujeres"),
    "cedaw": ("Secretaría de Relaciones Exteriores / ONU", "Ficha de la Convención sobre la Eliminación de Todas las Formas de Discriminación contra la Mujer (CEDAW)", "https://www.gob.mx/cms/uploads/attachment/file/14728/100039.pdf"),
    "onumujeres": ("ONU Mujeres México", "Oficina de ONU Mujeres en México: CEDAW, igualdad de género y empoderamiento de las mujeres", "https://mexico.unwomen.org/es"),
    "ine": ("Instituto Nacional Electoral", "Igualdad de género y no discriminación: paridad y violencia política contra las mujeres en razón de género", "https://igualdad.ine.mx/"),
}

STATS = [
    {"valor": "45.6", "suf": "%", "dec": 1, "titulo": "de las mujeres participa en la actividad económica, frente a 74.3 % de los hombres", "nota": "ENOE · diciembre de 2025", "fuente": "enoe"},
    {"valor": "23.9", "suf": "%", "dec": 1, "titulo": "del PIB equivale al trabajo doméstico y de cuidados no pagado, realizado en su mayoría por mujeres", "nota": "Cuenta Satélite TNRH · 2024", "fuente": "tnrh"},
    {"valor": "721", "suf": "", "dec": 0, "titulo": "víctimas de feminicidio registradas en 2025, frente a 853 en 2024", "nota": "SESNSP · cifras sujetas a actualización", "fuente": "sesnsp"},
]

DERECHOS = [
    {
        "id": "violencia", "titulo": "Vida libre de violencia",
        "resumen": "Toda mujer tiene derecho a vivir sin violencia en su casa, su escuela, su trabajo, la calle, los espacios digitales y frente a las instituciones.",
        "significa": [
            "La ley reconoce varios tipos de violencia: psicológica, física, patrimonial, económica, sexual, digital y mediática, entre otros.",
            "También reconoce dónde ocurre (modalidades): familiar, laboral y docente, en la comunidad, institucional, política, digital y feminicida.",
            "Las autoridades deben prevenir, atender, sancionar y reparar el daño, y pueden dictar órdenes de protección de forma inmediata.",
        ],
        "fundamento": [("Constitución, artículo 4 (reforma de 2024)", "dof2024"), ("Ley General de Acceso de las Mujeres a una Vida Libre de Violencia (2007)", "lgamvlv"), ("Convención de Belém do Pará, ratificada por México en 1998", "tratados")],
        "acciones": ["Emergencia: llama al 911.", "Orientación jurídica y psicológica gratuita: 079, opción 1.", "Presenta una denuncia en la Fiscalía de tu estado y solicita órdenes de protección."],
    },
    {
        "id": "igualdad", "titulo": "Igualdad sustantiva",
        "resumen": "No basta con que la ley diga que mujeres y hombres son iguales: el Estado debe garantizar que esa igualdad se cumpla en los hechos.",
        "significa": [
            "Desde 2024, la Constitución obliga al Estado a garantizar el goce y ejercicio del derecho a la igualdad sustantiva de las mujeres.",
            "Implica eliminar obstáculos legales, materiales y culturales que impiden el acceso a oportunidades.",
            "Las políticas públicas deben diseñarse con perspectiva de género.",
        ],
        "fundamento": [("Constitución, artículos 1 y 4", "cpeum"), ("Ley General para la Igualdad entre Mujeres y Hombres (2006)", "lgimh"), ("CEDAW, ratificada por México el 23 de marzo de 1981", "cedaw")],
        "acciones": ["Si sufres discriminación, puedes presentar una queja ante el Consejo Nacional para Prevenir la Discriminación (CONAPRED).", "Ante violaciones de derechos humanos por autoridades: Comisión Nacional o estatal de Derechos Humanos."],
    },
    {
        "id": "politica", "titulo": "Participación política y paridad",
        "resumen": "Las mujeres tienen derecho a votar, ser votadas y ocupar cargos públicos en igualdad de condiciones.",
        "significa": [
            "La reforma “Paridad en todo” (2019) exige paridad en los tres Poderes, en los tres órdenes de gobierno y en los organismos autónomos.",
            "Los partidos deben postular candidaturas de forma paritaria.",
            "La violencia política contra las mujeres en razón de género está reconocida y sancionada desde 2020.",
        ],
        "fundamento": [("Constitución, artículos 35 y 41 (reforma de 2019)", "paridad"), ("INE: igualdad de género y violencia política", "ine")],
        "acciones": ["Si vives violencia política, denuncia ante el INE, el instituto electoral de tu estado o la Fiscalía Especializada en Delitos Electorales."],
    },
    {
        "id": "trabajo", "titulo": "Trabajo digno e igualdad salarial",
        "resumen": "A trabajo igual corresponde salario igual, sin importar el sexo o el género.",
        "significa": [
            "La reforma constitucional de 2024 al artículo 123 prohíbe la brecha salarial por razones de género.",
            "Ninguna empresa puede pedir certificado de no embarazo para contratar, mantener o ascender a una trabajadora.",
            "Las trabajadoras embarazadas tienen derecho a 12 semanas de descanso con goce de salario (seis antes y seis después del parto, que pueden transferirse en parte) y a reposos para la lactancia.",
        ],
        "fundamento": [("Constitución, artículo 123 (reforma de 2024)", "dof2024"), ("Ley Federal del Trabajo, artículos 133 y 170", "lft")],
        "acciones": ["Asesoría laboral gratuita: Procuraduría Federal de la Defensa del Trabajo (PROFEDET).", "Para conciliar con tu empleador: Centro Federal de Conciliación y Registro Laboral o el centro de tu estado."],
    },
    {
        "id": "salud", "titulo": "Salud sexual y reproductiva",
        "resumen": "Las mujeres tienen derecho a decidir de manera libre e informada sobre su cuerpo, su salud y su maternidad.",
        "significa": [
            "En 2021 la Suprema Corte declaró inconstitucional castigar de forma absoluta el aborto (acción de inconstitucionalidad 148/2017).",
            "En 2023 la Corte declaró inconstitucional el delito de aborto voluntario en el Código Penal Federal; las instituciones federales de salud deben prestar el servicio.",
            "Las víctimas de violación tienen derecho a atención médica de urgencia, anticoncepción de emergencia e interrupción del embarazo (NOM-046-SSA2-2005).",
        ],
        "fundamento": [("SCJN, Amparo en revisión 267/2023", "scjn2023"), ("Constitución, artículo 4", "cpeum")],
        "acciones": ["Acude a cualquier institución pública de salud.", "La regulación varía por estado: consulta la legislación de tu entidad."],
    },
    {
        "id": "justicia", "titulo": "Acceso a la justicia",
        "resumen": "Toda mujer tiene derecho a que su caso se investigue con perspectiva de género, sin revictimización y con asesoría gratuita.",
        "significa": [
            "Las autoridades deben recibir tu denuncia; no pueden negarse ni obligarte a “conciliar” con tu agresor.",
            "Tienes derecho a asesoría jurídica, atención psicológica, intérprete si lo necesitas y a la reparación del daño.",
            "Las juezas y los jueces deben juzgar con perspectiva de género.",
        ],
        "fundamento": [("Constitución, artículos 17 y 20", "cpeum"), ("Ley General de Acceso de las Mujeres a una Vida Libre de Violencia", "lgamvlv")],
        "acciones": ["Fiscalía de tu estado o Centro de Justicia para las Mujeres más cercano.", "Comisión Ejecutiva de Atención a Víctimas (CEAV) para asesoría y acompañamiento."],
    },
]

# ENDIREH 2021: prevalencia nacional, mujeres de 15 años y más
TIPOS_VIOLENCIA = [
    {"id": "psicologica", "nombre": "Psicológica", "vida": 51.6, "ultimo": 29.4, "def": "Cualquier acto u omisión que daña la estabilidad emocional.", "ejemplos": ["Insultos, humillaciones o amenazas", "Celos y control de con quién hablas o a dónde vas", "Aislamiento, abandono o indiferencia"]},
    {"id": "sexual", "nombre": "Sexual", "vida": 49.7, "ultimo": 23.3, "def": "Cualquier acto que degrada o daña el cuerpo o la sexualidad de la víctima; atenta contra su libertad, dignidad e integridad.", "ejemplos": ["Acoso u hostigamiento sexual", "Tocamientos sin consentimiento", "Violación"]},
    {"id": "fisica", "nombre": "Física", "vida": 34.7, "ultimo": 10.2, "def": "Cualquier acto que causa daño no accidental usando la fuerza física, armas u objetos.", "ejemplos": ["Golpes, empujones o jalones", "Agresiones con objetos o armas", "Intentos de asfixia"]},
    {"id": "economica", "nombre": "Económica, patrimonial y discriminación", "vida": 27.4, "ultimo": 16.2, "def": "Actos que afectan la supervivencia económica o los bienes de la víctima, incluida la discriminación laboral.", "ejemplos": ["Controlar o retener el dinero o el salario", "Destruir o esconder documentos y pertenencias", "Pagar menos por el mismo trabajo"]},
]

AMBITOS = [
    {"nombre": "Comunitario (calle, transporte, espacios públicos)", "vida": 45.6},
    {"nombre": "Pareja actual o última", "vida": 39.9},
]

CATEGORIAS = ["Todos", "Leyes", "Política", "Tratados", "Justicia", "Instituciones"]

HITOS = [
    {"anio": "1953", "fecha": "17 de octubre", "cat": "Política", "titulo": "Voto de las mujeres a nivel federal", "texto": "Se reforma el artículo 34 constitucional y las mujeres obtienen la ciudadanía plena para votar y ser votadas en elecciones federales.", "fuente": "cpeum"},
    {"anio": "1974", "fecha": "31 de diciembre", "cat": "Leyes", "titulo": "Igualdad ante la ley", "texto": "El artículo 4 de la Constitución establece que el varón y la mujer son iguales ante la ley.", "fuente": "cpeum"},
    {"anio": "1981", "fecha": "23 de marzo", "cat": "Tratados", "titulo": "México ratifica la CEDAW", "texto": "La Convención de la ONU sobre la Eliminación de Todas las Formas de Discriminación contra la Mujer obliga al país a eliminar la discriminación en todos los ámbitos.", "fuente": "cedaw"},
    {"anio": "1998", "fecha": "12 de noviembre", "cat": "Tratados", "titulo": "Convención de Belém do Pará", "texto": "México ratifica el tratado interamericano para prevenir, sancionar y erradicar la violencia contra la mujer. Se publicó en el DOF el 19 de enero de 1999.", "fuente": "tratados"},
    {"anio": "2006", "fecha": "2 de agosto", "cat": "Leyes", "titulo": "Ley General para la Igualdad entre Mujeres y Hombres", "texto": "Establece la política nacional en materia de igualdad y los mecanismos para lograrla.", "fuente": "lgimh"},
    {"anio": "2007", "fecha": "1 de febrero", "cat": "Leyes", "titulo": "Ley General de Acceso de las Mujeres a una Vida Libre de Violencia", "texto": "Define los tipos y modalidades de violencia, las órdenes de protección y la alerta de violencia de género.", "fuente": "lgamvlv"},
    {"anio": "2014", "fecha": "10 de febrero", "cat": "Política", "titulo": "Paridad en candidaturas", "texto": "La Constitución obliga a los partidos a postular candidaturas paritarias a cargos legislativos.", "fuente": "ine"},
    {"anio": "2019", "fecha": "6 de junio", "cat": "Política", "titulo": "“Paridad en todo”", "texto": "Reforma a nueve artículos constitucionales: la paridad rige en los tres Poderes, los tres órdenes de gobierno y los organismos autónomos.", "fuente": "paridad"},
    {"anio": "2020", "fecha": "13 de abril", "cat": "Leyes", "titulo": "Violencia política en razón de género", "texto": "Una reforma a ocho leyes reconoce y sanciona la violencia política contra las mujeres.", "fuente": "ine"},
    {"anio": "2021", "fecha": "1 de junio", "cat": "Leyes", "titulo": "“Ley Olimpia” a nivel federal", "texto": "Se reconoce la violencia digital y mediática y se sanciona la difusión de contenido íntimo sin consentimiento.", "fuente": "lgamvlv"},
    {"anio": "2021", "fecha": "7 de septiembre", "cat": "Justicia", "titulo": "La Corte y el derecho a decidir", "texto": "La Suprema Corte declara inconstitucional criminalizar de manera absoluta el aborto (caso Coahuila).", "fuente": ""},
    {"anio": "2023", "fecha": "6 de septiembre", "cat": "Justicia", "titulo": "Aborto fuera del Código Penal Federal", "texto": "La Primera Sala de la SCJN declara inconstitucional el delito de aborto voluntario en el Código Penal Federal.", "fuente": "scjn2023"},
    {"anio": "2024", "fecha": "1 de octubre", "cat": "Política", "titulo": "Primera presidenta de México", "texto": "Claudia Sheinbaum Pardo asume la Presidencia de la República, la primera mujer en ocupar el cargo.", "fuente": ""},
    {"anio": "2024", "fecha": "15 de noviembre", "cat": "Leyes", "titulo": "Igualdad sustantiva en la Constitución", "texto": "Reforma a siete artículos: igualdad sustantiva, perspectiva de género, vida libre de violencia y eliminación de la brecha salarial.", "fuente": "dof2024"},
    {"anio": "2024", "fecha": "28 de noviembre", "cat": "Instituciones", "titulo": "Nace la Secretaría de las Mujeres", "texto": "La reforma a la Ley Orgánica de la Administración Pública Federal transforma al Inmujeres en Secretaría de Estado.", "fuente": "semujeres"},
    {"anio": "2025", "fecha": "1 de mayo", "cat": "Instituciones", "titulo": "Línea de las Mujeres 079, opción 1", "texto": "Inicia el servicio nacional gratuito de orientación jurídica y psicológica, las 24 horas.", "fuente": "semujeres"},
]

LINEAS = [
    {"numero": "911", "extra": "", "nombre": "Emergencias", "texto": "Si tu vida o la de alguien más está en riesgo en este momento.", "destacado": True},
    {"numero": "079", "extra": "opción 1", "nombre": "Línea de las Mujeres", "texto": "Orientación jurídica y psicológica y canalización. Gratuita y confidencial, las 24 horas, los 365 días.", "destacado": False},
    {"numero": "089", "extra": "", "nombre": "Denuncia anónima", "texto": "Para reportar un delito sin dar tu nombre.", "destacado": False},
]

PASOS = [
    ("Ponte a salvo", "Si estás en peligro inmediato, llama al 911 o busca un lugar seguro con personas de confianza."),
    ("Pide orientación", "En la Línea de las Mujeres (079, opción 1) te escuchan, te orientan sobre tus opciones y te canalizan a servicios de tu estado."),
    ("Guarda evidencias", "Mensajes, fotos, audios, certificados médicos o nombres de testigos ayudan a sostener una denuncia."),
    ("Denuncia y pide protección", "Acude a la Fiscalía o a un Centro de Justicia para las Mujeres. Puedes solicitar órdenes de protección y asesoría jurídica gratuita."),
]

PREGUNTAS = [
    ("¿Qué es una orden de protección?", "Es una medida urgente que dicta una autoridad (Ministerio Público, jueza o juez) para proteger a una mujer en riesgo; por ejemplo, prohibir que el agresor se acerque o se comunique con ella, o retirarlo del domicilio. La Ley General de Acceso establece que son personales, intransferibles y de urgente aplicación en función del interés superior de la víctima."),
    ("¿Qué es la igualdad sustantiva?", "Es la igualdad en los hechos, no solo en el papel. Significa que mujeres y hombres tengan las mismas oportunidades reales de acceder a derechos como la educación, el trabajo, la salud o la participación política, eliminando las barreras que lo impiden."),
    ("¿Qué es la “Ley Olimpia”?", "Es el nombre con el que se conoce al conjunto de reformas que reconocen la violencia digital: difundir, compartir o amenazar con publicar imágenes o videos íntimos sin consentimiento. Lleva el nombre de Olimpia Coral Melo, activista que impulsó estos cambios en varios estados y a nivel federal."),
    ("¿Qué es una Alerta de Violencia de Género (AVGM)?", "Es un mecanismo de la Ley General de Acceso que obliga a las autoridades de un territorio a tomar acciones urgentes cuando hay violencia feminicida o un agravio que impide el ejercicio de los derechos de las mujeres."),
    ("¿Me pueden negar una denuncia?", "No. Las fiscalías deben recibirla. Si te la niegan, te desalientan o te piden “arreglarte” con el agresor, puedes pedir hablar con la persona titular, acudir a un Centro de Justicia para las Mujeres o presentar una queja ante la Comisión de Derechos Humanos."),
]
