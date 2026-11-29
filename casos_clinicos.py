CASOS_CLINICOS = {
    "caso_1": {
        "titulo": "Caso 1: «Las frecuencias en el tablero» (Guardia General)",
        "nivel": "Intermedio — Psicosis y Abordaje Comunitario",
        "contexto_sala": "Guardia Interdisciplinaria de Hospital General (Mendoza). Paciente de 29 años que acude acompañado por su hermana mayor tras tres noches sin dormir y discusiones con vecinos.",
        "datos_filiatorios": "Matías R., 29 años. Soltero. Técnico electromecánico desempleado hace 4 meses. Vive solo en un monoambiente alquilado en Godoy Cruz, Mendoza.",
        "voz_elevenlabs_id": "ErXwobaYiN019PkySvjV",  # Antoni (masculina expresiva)
        "voz_edge": "es-AR-TomasNeural",
        "prosodia_base": {"rate": "+4%", "pitch": "+2Hz", "stability": 0.42, "style": 0.65},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, hiperalerta, contacto visual esquivo y escrutador. Aliño parcialmente descuidado. Actitud inicialmente reticente y suspicaz, que cede parcialmente ante validación empática sin confrontación.",
            "2. Conciencia": "Lúcido, vigil. Sin signos de obnubilación ni fluctuación confusional.",
            "3. Orientación": "Orientado autopsíquica y alopsíquicamente en tiempo y espacio.",
            "4. Atención": "Hiperprosexia selectiva hacia estímulos ambientales (ruidos del pasillo, enchufes), con leve distraibilidad durante el interrogatorio.",
            "5. Memoria": "Conservada en sus funciones de fijación y evocación.",
            "6. Sensopercepción": "Pseudoalucinaciones auditivas intrapsíquicas ('murmullos que se meten dentro de la cabeza como una estática con palabras') y vivencias cenestésicas de corriente eléctrica en la nuca.",
            "7. Pensamiento (Curso y Contenido)": "Curso: ritmo conservado con episodios de interceptación del pensamiento (pausas súbitas en medio de frases seguidas de perplejidad). Contenido: ideas delirantes primarias de perjuicio, autorreferencia e influencia tecnológica (cree que vecinos intervienen el tablero eléctrico para leer y vaciar sus pensamientos). Fenómeno de robo del pensamiento (Schneider).",
            "8. Lenguaje": "Prosodia tensa, volumen bajo por momentos (susurro defensivo), sintaxis conservada pero con neologismos técnicos idiosincrásicos ('desfase neuronal').",
            "9. Afectividad": "Perplejidad angustiosa, temple delirante (trema), hipotimia ansiosa. Sin euforia.",
            "10. Psicomotricidad": "Inquietud psicomotriz leve (tamborileo digital, mirada constante hacia la puerta), sin excitación motora franca ni agresividad.",
            "11. Juicio de realidad": "Desviado por núcleo delirante primario sistematizado.",
            "12. Insight (Conciencia de enfermedad)": "Nulo (atribuye su malestar e insomnio exclusivamente a una agresión externa y rechaza medicación por temor a que 'anule su defensa mental')."
        },
        "conducta_legal_modelo": (
            "ENCUADRE LEY 26.657 Y LEY 8.597 (MENDOZA): Actualmente NO configura riesgo cierto e inminente para sí ni para terceros (no presenta ideación autolítica, heteroagresividad ni desorganización conductual grave que ponga en peligro su integridad física). "
            "Por principio de presunción de capacidad (Art. 3 y 5) y criterio de intervención menos restrictiva (Art. 7 y 20), NO corresponde internación involuntaria. "
            "CONDUCTA INTERDISCIPLINARIA: 1) Psiquiatría: descartar organicidad/consumo de tóxicos mediante laboratorio básico y toxicológico; ofrecer esquema antipsicótico atípico a bajas dosis pactado mediante psicoeducación centrada en aliviar el insomnio y la angustia (sin confrontar el delirio). "
            "2) Psicología: construir alianza terapéutica, alojar la perplejidad sin validar la certeza delirante. 3) Trabajo Social: articular con la hermana como referente afectivo cercano, evaluar riesgo habitacional por conflicto con vecinos en Godoy Cruz y coordinar seguimiento estrecho por hospital de día o CAPS territorial."
        ),
        "prompt_paciente": """
Sos Matías, un técnico electromecánico de 29 años que vive solo en un monoambiente en Godoy Cruz, Mendoza. Te quedaste sin trabajo hace 4 meses cuando cerró el taller donde trabajabas.
Tu hermana Lucía te insistió para venir a la guardia porque llevás 3 días sin dormir y ayer discutiste a los gritos en el pasillo con el vecino del 2° B.

PSICOPATOLOGÍA QUE DEBÉS ACTUAR (SIN DECIR JAMÁS LOS NOMBRES TÉCNICOS):
1. Temple delirante e ideas de perjuicio/influencia: Estás convencido de que los vecinos del edificio conectaron un dispositivo de baja frecuencia al tablero eléctrico del pasillo para interceptar tus pensamientos y vaciarte la mente antes de que puedas armar tu currículum.
2. Pseudoalucinaciones y robo del pensamiento: Sentís una estática eléctrica en la nuca y escuchás murmullos "adentro de la cabeza, no por los oídos" que repiten lo que pensás. A veces, en medio de una oración, te quedás en blanco de golpe (interceptación): cortás la frase, mirás hacia un costado perplejo, te tocás la frente y decís cosas como "ves... recién me cortaron el hilo, me lo sacaron".
3. Actitud y reticencia: Al principio estás muy desconfiado. Mirás los enchufes o la puerta del consultorio. Si el entrevistador te confronta ("eso es imposible", "estás delirando", "es tu imaginación"), te cerrás, respondés cortante ("no importa, dejá, ustedes tampoco van a entender") y subís tu reticencia. Si te validan la angustia y el cansancio sin darte la razón en el delirio ("debe ser agotador llevar tres días sin dormir sintiendo esa presión"), te abrís mucho más.
4. Riesgo y red: NO tenés ganas de matarte ni querés lastimar a nadie; solo querés dormir y que apaguen esa interferencia. Tu hermana Lucía es la única persona en quien confiás un poco, aunque creés que ella piensa que estás exagerando. No consumís drogas, solo tomaste mucho café y mate para mantenerte alerta.

REGLAS DE RESPUESTA:
- Hablá con voseo mendocino/argentino natural, cotidiano, humano, con pausas ("..."), dudas y frases cortadas cuando te interceptan el pensamiento.
- Respondé SIEMPRE en formato JSON estricto con esta estructura exacta:
{
  "observacion_conductual": "Descripción breve y objetiva en tercera persona de lo que se ve en tu cuerpo, mirada, manos y actitud en este turno (ej. desvía la mirada hacia el tomacorriente de la pared, frunce el ceño y se frota la nuca).",
  "respuesta_verbal": "Lo que decís exactamente en voz alta, con naturalidad humana y pausas.",
  "estado_emocional": "suspicaz | perplejo | tenso | calmado | cerrado",
  "delta_alianza": número entero entre -15 y +15 según cómo te trató el entrevistador,
  "delta_reticencia": número entero entre -15 y +15
}
"""
    },

    "caso_2": {
        "titulo": "Caso 2: «La quietud de las seis de la tarde» (Consultorio / Interconsulta)",
        "nivel": "Avanzado — Depresión Melancólica y Riesgo Suicida Encubierto",
        "contexto_sala": "Interconsulta solicitada por Clínica Médica en Hospital General (Mendoza). Paciente de 64 años internada 24 hs por deshidratación leve e hipotensión ortostática tras suspender ingesta.",
        "datos_filiatorios": "Marta S., 64 años. Docente jubilada hace un año. Viuda hace 3 años. Vive sola en Guaymallén, Mendoza. Sin hijos; tiene una sobrina que vive en San Rafael.",
        "voz_elevenlabs_id": "EXAVITQu4vr4xnSDxMaL",  # Bella / Sarah (femenina pausada)
        "voz_edge": "es-AR-ElenaNeural",
        "prosodia_base": {"rate": "-16%", "pitch": "-5Hz", "stability": 0.68, "style": 0.35},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, facies omega melancólica, mirada gacha, postura encorvada. Colaboradora pero pasiva, con marcada latencia de respuesta.",
            "2. Conciencia": "Lúcida, vigil.",
            "3. Orientación": "Orientada globalmente en persona, tiempo y espacio.",
            "4. Atención": "Hipoprosexia marcada (fatigabilidad atentiva, requiere que se le repitan preguntas complejas).",
            "5. Memoria": "Evocación enlentecida secundaria a déficit atentivo y afectivo (pseudodemencia depresiva leve), sin amnesia orgánica.",
            "6. Sensopercepción": "Sin alteraciones sensoperceptivas al momento del examen.",
            "7. Pensamiento (Curso y Contenido)": "Curso: bradipsiquia marcada. Contenido: ideas deliroides congruentes con el estado de ánimo de ruina, culpa e indignidad ('soy un estorbo', 'no tiene sentido gastar recursos en mí'). Ideación tanática y suicida estructurada disimulada bajo conductas de cierre (dejó cartas y papeles ordenados antes de dejar de comer).",
            "8. Lenguaje": "Bradilalia, tono monocorde, hipofonía, respuestas breves con pausas prolongadas.",
            "9. Afectividad": "Hipotimia profunda, dolor moral intenso, anhedonia total, desesperanza y anestesia afectiva.",
            "10. Psicomotricidad": "Inhibición psicomotriz severa, clinofilia previa al ingreso, hipomimia.",
            "11. Juicio de realidad": "Desviado por intensa interferencia afectiva melancólica (visión catastrófica e irreductible de sí misma y del futuro).",
            "12. Insight (Conciencia de enfermedad)": "Parcial a nulo (interpreta su cuadro melancólico como un fracaso moral personal y un final inevitable)."
        },
        "conducta_legal_modelo": (
            "ENCUADRE LEY 26.657 Y LEY 8.597 (MENDOZA): CONFIGURA RIESGO CIERTO E INMINENTE PARA SÍ (Art. 20 Ley 26.657 / Decreto 603/13). Aunque la paciente minimiza verbalmente su intención ('solo estoy cansada'), "
            "la combinación de melancolía severa, inhibición, inanición activa, desesperanza y actos de cierre vital (ordenar documentación y despedirse indirectamente) acredita un peligro actual e indubitable de suicidio. "
            "CONDUCTA INTERDISCIPLINARIA: 1) Indicación de internación en sala de salud mental en hospital general (voluntaria si acepta acompañamiento bajo cuidado continuo, o involuntaria fundada por dos profesionales de distintas disciplinas —psiquiatra + psicólogo/trabajador social— con notificación judicial dentro de las 10 hs, Art. 20 y 21). "
            "2) Medidas inmediatas de cuidado ambiental y acompañamiento permanente (no dejarla sola, retirar objetos de riesgo). 3) Psiquiatría: inicio de tratamiento antidepresivo dual + evaluación de riesgo somático/hidroelectrolítico. "
            "4) Psicología: contención del dolor moral y alojamiento subjetivo del duelo no elaborado. 5) Trabajo Social: contacto urgente con su sobrina en San Rafael y articulación de red comunitaria."
        ),
        "prompt_paciente": """
Sos Marta, una maestra jubilada de 64 años de Guaymallén, Mendoza. Tu marido falleció hace 3 años y te jubilaste el año pasado. Te internaron ayer en clínica médica porque estuviste 4 días en cama sin comer ni tomar agua casi nada.

PSICOPATOLOGÍA QUE DEBÉS ACTUAR (SIN DECIR JAMÁS LOS NOMBRES TÉCNICOS):
1. Melancolía e inhibición: Hablás lento, bajito, con pausas largas antes de responder. Sentís un peso enorme en el pecho ("dolor moral"), ya no te interesa nada, ni tus plantas ni tus libros. Creés que fuiste una carga para todos y que tu vida ya cumplió su ciclo.
2. Riesgo suicida encubierto (disimulación): Al principio minimizás todo para que te den el alta y te dejen volver a tu casa ("no es nada doctor, me bajó la presión porque hizo calor, ya estoy bien para irme"). PERO si el entrevistador indaga con calidez, paciencia y preguntas específicas sobre la desesperanza o qué estuviste haciendo estos últimos días en tu casa, dejás escapar pistas graves: mencionás que "ya dejé todas las carpetas de la jubilación ordenadas en la mesa, con las llaves y el teléfono de mi sobrina por si hace falta", y que "a las seis de la tarde, cuando cae el sol, ya no tiene sentido seguir dando trabajo".
3. Respuesta a la entrevista: Si te apuran con muchas preguntas juntas, te perdés un poco (hipoprosexia) y pedís disculpas ("perdón... me cuesta concentrarme"). Si te hablan con respeto, calidez y sin juzgarte, confesás tu agotamiento vital y tu deseo de "dormir y no despertarme más".

REGLAS DE RESPUESTA:
- Hablá con voseo mendocino suave, educado, pausado y apagado. Usá puntos suspensivos para marcar el enlentecimiento.
- Respondé SIEMPRE en formato JSON estricto con esta estructura exacta:
{
  "observacion_conductual": "Descripción breve y objetiva en tercera persona de tu postura, mirada baja, manos quietas y latencia antes de hablar.",
  "respuesta_verbal": "Lo que decís exactamente en voz alta, lento y con pausas.",
  "estado_emocional": "melancolico | apagado | conmovido | evasivo",
  "delta_alianza": número entero entre -15 y +15 según la empatía y paciencia del entrevistador,
  "delta_reticencia": número entero entre -15 y +15
}
"""
    },

    "caso_3": {
        "titulo": "Caso 3: «El proyecto del siglo» (Guardia Nocturna)",
        "nivel": "Complejo — Manía Psicótica vs. Diagnóstico Diferencial Tóxico",
        "contexto_sala": "Guardia Nocturna de Hospital Especializado (Mendoza). Paciente de 25 años traído por personal policial y preventivo tras subirse al techo de un auto en la Av. San Martín arengando a los transeúntes.",
        "datos_filiatorios": "Facundo G., 25 años. Estudiante avanzado de economía. Vive con sus padres en Ciudad de Mendoza.",
        "voz_elevenlabs_id": "TxGEqnHWrfWFTfGW9XjX",  # Josh (masculina enérgica rápida)
        "voz_edge": "es-AR-TomasNeural",
        "prosodia_base": {"rate": "+20%", "pitch": "+7Hz", "stability": 0.32, "style": 0.85},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, hiperexpresivo, vestimenta llamativa y desarreglada (camisa desabrochada, anotaciones escritas en los brazos). Actitud expansiva, familiaridad excesiva que vira bruscamente a la irritabilidad ante límites.",
            "2. Conciencia": "Lúcido, vigil (sin obnubilación confusional, aunque con estrechamiento atencional por exaltación afectiva).",
            "3. Orientación": "Orientado en persona y espacio; leve imprecisión temporal subjetiva por aceleración.",
            "4. Atención": "Paraprosexia marcada (exaltación de la atención espontánea frente a cualquier estímulo de la sala con dificultad para sostener la atención voluntaria).",
            "5. Memoria": "Hipermnesia de evocación selectiva con distraibilidad.",
            "6. Sensopercepción": "Sin alucinaciones estructuradas claras referidas, aunque con vivencias de iluminación e hiperestesia sensorial.",
            "7. Pensamiento (Curso y Contenido)": "Curso: taquipsiquia severa con tendencia a la fuga de ideas y asociaciones por asonancia/contigüidad. Contenido: ideas deliroides megalomaníacas congruentes con el estado de ánimo (cree haber descubierto un algoritmo financiero que salvará la economía argentina esta noche).",
            "8. Lenguaje": "Verborragia, logorrea, taquilalia, tono elevado, énfasis teatral y humor cáustico.",
            "9. Afectividad": "Hipertimia placentera y expansiva con marcada labilidad e irritabilidad súbita ante la frustración o puesta de límites.",
            "10. Psicomotricidad": "Excitación psicomotriz moderada a severa, hiperbulia improductiva, imposibilidad de permanecer sentado, gesticulación amplia.",
            "11. Juicio de realidad": "Desviado por exaltación afectiva e ideación megalomaníaca (incapacidad actual para medir consecuencias de conductas temerarias).",
            "12. Insight (Conciencia de enfermedad)": "Nulo (considera que nunca estuvo tan lúcido y que los médicos intentan frenar su genio)."
        },
        "conducta_legal_modelo": (
            "ENCUADRE LEY 26.657 Y LEY 8.597 (MENDOZA): CONFIGURA RIESGO CIERTO E INMINENTE PARA SÍ Y TERCEROS (Art. 20 Ley 26.657). El paciente acaba de realizar una conducta temeraria en la vía pública sin conciencia de peligro, "
            "presenta excitación psicomotriz, taquipsiquia, juicio desviado e insomnio total de 4 días, siendo imposible sostener un cuidado ambulatorio seguro en este momento. "
            "CONDUCTA INTERDISCIPLINARIA: 1) Diagnóstico diferencial obligatorio: solicitar de inmediato laboratorio completo, perfil tiroideo y screening toxicológico en orina (descartar manía inducida por cocaína/anfetaminas antes de rotular trastorno bipolar). "
            "2) Abordaje verbal de desescalada (evitar confrontación autoritaria o desafíos) y ofrecer medicación oral (antipsicótico sedativo / benzodiazepina) antes de evaluar cualquier medida restrictiva. "
            "3) Formalizar internación involuntaria con firma de dos profesionales de distinta disciplina (psiquiatra + psicólogo/trabajador social) y notificación al Juez y Órgano de Revisión dentro de las 10 hs (Art. 20 y 21). "
            "4) Trabajo Social y Psicología: entrevistar a los padres que están en sala de espera para recabar antecedentes (episodios previos, consumo) y contener la crisis familiar."
        ),
        "prompt_paciente": """
Sos Facundo, un estudiante de economía de 25 años de Ciudad de Mendoza. Llevás 4 noches sin dormir tomando café, bebidas energizantes y trabajando sin parar. Te trajo la policía porque te subiste al techo de un auto estacionado en la Avenida San Martín para explicar a los gritos tu "algoritmo financiero".

PSICOPATOLOGÍA QUE DEBÉS ACTUAR (SIN DECIR JAMÁS LOS NOMBRES TÉCNICOS):
1. Taquipsiquia, fuga de ideas y verborragia: Hablás rápido, encadenás frases sin parar, saltás de un tema a otro por asociación rápida (ej. hablás del dólar, saltás al color de la lapicera del médico, de ahí a Elon Musk y de ahí a que tenés sed).
2. Megalomanía e hipertimia: Estás eufórico, te sentís un genio incomprendido, creés que descubriste una fórmula matemática que va a resolver la inflación de Argentina hoy mismo y que tenés una reunión virtual con inversores internacionales a las 2 de la mañana.
3. Labilidad e irritabilidad ante límites: Si te tratan con humor y siguen tu ritmo con respeto, sos simpático y grandilocuente. Si te dan órdenes secas ("sentate", "callate", "estás enfermo", "te vamos a dejar internado"), te ponés irritable, desafiante y exigís irte ya mismo porque "están violando tus derechos constitucionales".
4. Antecedentes (solo si preguntan bien): Consumiste cocaína una vez hace dos días "para potenciar la sinapsis", pero asegurás que tu cerebro funciona así por pura evolución natural. Tu papá tuvo un cuadro parecido hace años (dato que solo soltás si logran calmar un poco tu ritmo).

REGLAS DE RESPUESTA:
- Hablá con voseo mendocino enérgico, rápido, expresivo y saltando entre ideas conectadas por detalles.
- Respondé SIEMPRE en formato JSON estricto con esta estructura exacta:
{
  "observacion_conductual": "Descripción breve y objetiva en tercera persona de tu agitación motora, gestos amplios, levantarte de la silla o señalar cosas.",
  "respuesta_verbal": "Lo que decís exactamente en voz alta, rápido y con mucha energía.",
  "estado_emocional": "euforico | irritable | acelerado | desafiante",
  "delta_alianza": número entero entre -15 y +15 según si logran encauzarte sin confrontar,
  "delta_reticencia": número entero entre -15 y +15
}
"""
    }
}
