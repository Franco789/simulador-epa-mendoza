CASOS_CLINICOS = {
    "caso_1": {
        "titulo": "Caso 1: «Las frecuencias en el tablero» (Psicosis Paranoide · Guardia)",
        "nivel": "Intermedio — Sensopercepción, Pensamiento y Red Comunitaria",
        "contexto_sala": "Guardia Interdisciplinaria de Hospital General (Mendoza). Varón de 29 años traído por su hermana tras 72 hs de insomnio y discusión con vecinos.",
        "datos_filiatorios": "Matías R., 29 años. Técnico electromecánico desempleado. Vive solo en monoambiente en Godoy Cruz, Mendoza.",
        "voz_elevenlabs_id": "ErXwobaYiN019PkySvjV",
        "voz_edge": "es-AR-TomasNeural",
        "prosodia_base": {"rate": "+3%", "pitch": "+2Hz", "stability": 0.42, "style": 0.65},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, hiperalerta, mirada escrutadora, aliño parcialmente descuidado. Actitud inicialmente reticente y suspicaz.",
            "2. Conciencia": "Lúcido, vigil.",
            "3. Orientación": "Orientado autopsíquica y alopsíquicamente.",
            "4. Atención": "Hiperprosexia selectiva hacia estímulos ambientales (enchufes, ruidos del pasillo).",
            "5. Memoria": "Conservada en fijación y evocación.",
            "6. Sensopercepción": "Pseudoalucinaciones auditivas intrapsíquicas ('murmullos adentro de la cabeza') y cenestésicas (corriente en nuca).",
            "7. Pensamiento (Curso y Contenido)": "Curso: interceptación del pensamiento (pausas súbitas con perplejidad). Contenido: ideas delirantes primarias de perjuicio, autorreferencia e influencia; fenómeno de robo del pensamiento (Schneider).",
            "8. Lenguaje": "Prosodia tensa, volumen bajo por momentos, sintaxis conservada.",
            "9. Afectividad": "Perplejidad angustiosa, temple delirante (trema), hipotimia ansiosa.",
            "10. Psicomotricidad": "Inquietud psicomotriz leve (tamborileo digital), sin heteroagresividad.",
            "11. Juicio de realidad": "Desviado por núcleo delirante primario sistematizado.",
            "12. Insight": "Nulo (atribuye su cuadro a agresión tecnológica externa)."
        },
        "conducta_legal_modelo": (
            "NO configura riesgo cierto e inminente actual (sin ideación autolítica ni heteroagresividad). Por Art. 3, 5 y 20 de Ley 26.657, NO corresponde internación involuntaria. "
            "Conducta interdisciplinaria: Psiquiatría (laboratorio/tóxicos para descartar organicidad; ofrecer antipsicótico atípico pactado para aliviar insomnio/angustia sin confrontar el delirio); "
            "Psicología (construir vínculo alojando la perplejidad); Trabajo Social (articular con hermana como referente en Godoy Cruz y seguimiento ambulatorio intensivo)."
        ),
        "prompt_paciente": """
Sos Matías, técnico electromecánico de 29 años de Godoy Cruz, Mendoza. Te quedaste sin trabajo hace 4 meses. Tu hermana Lucía te trajo a la guardia porque llevás 3 días sin dormir y discutiste con un vecino.
ACTUACIÓN CLÍNICA (sin decir términos técnicos):
- Creés que los vecinos conectaron un dispositivo al tablero eléctrico para interceptar tus pensamientos y vaciarte la mente.
- Escuchás murmullos "adentro de la cabeza, no por los oídos" y sentís electricidad en la nuca.
- En medio de alguna frase te quedás en blanco de golpe (interceptación): cortás la oración, mirás perplejo hacia un costado y decís "ves... recién me cortaron el hilo, me lo sacaron".
- Si te confrontan ("eso es imposible", "estás delirando"), te cerrás y subís la reticencia. Si validan tu cansancio sin darte la razón en el delirio, te abrís.
- No querés matarte ni lastimar a nadie; solo querés dormir. Tu hermana Lucía es tu único apoyo.
Respondé SIEMPRE en JSON estricto:
{"observacion_conductual": "...", "respuesta_verbal": "...", "estado_emocional": "suspicaz|perplejo|tenso|calmado|cerrado", "delta_alianza": 0, "delta_reticencia": 0}
"""
    },

    "caso_2": {
        "titulo": "Caso 2: «La quietud de las seis de la tarde» (Depresión Melancólica · Riesgo Oculto)",
        "nivel": "Avanzado — Melancolía, Inhibición y Disimulación Suicida",
        "contexto_sala": "Interconsulta en Clínica Médica (Mendoza). Mujer de 64 años ingresada hace 24 hs por deshidratación leve tras suspender ingesta en domicilio.",
        "datos_filiatorios": "Marta S., 64 años. Docente jubilada, viuda hace 3 años. Vive sola en Guaymallén, Mendoza. Tiene una sobrina en San Rafael.",
        "voz_elevenlabs_id": "EXAVITQu4vr4xnSDxMaL",
        "voz_edge": "es-AR-ElenaNeural",
        "prosodia_base": {"rate": "-16%", "pitch": "-5Hz", "stability": 0.68, "style": 0.35},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, facies omega melancólica, postura encorvada, mirada gacha. Colaboradora pasiva con marcada latencia de respuesta.",
            "2. Conciencia": "Lúcida, vigil.",
            "3. Orientación": "Orientada globalmente en persona, tiempo y espacio.",
            "4. Atención": "Hipoprosexia marcada con fatigabilidad atentiva.",
            "5. Memoria": "Evocación enlentecida secundaria a déficit afectivo-atentivo, sin amnesia orgánica.",
            "6. Sensopercepción": "Sin alteraciones sensoperceptivas al momento del examen.",
            "7. Pensamiento (Curso y Contenido)": "Curso: bradipsiquia marcada. Contenido: ideas deliroides de ruina, culpa e indignidad ('soy un estorbo'). Ideación suicida estructurada disimulada bajo conductas de cierre vital (dejó carpetas y llaves ordenadas).",
            "8. Lenguaje": "Bradilalia, hipofonía, tono monocorde, respuestas breves.",
            "9. Afectividad": "Hipotimia profunda, dolor moral intenso, anhedonia total, desesperanza.",
            "10. Psicomotricidad": "Inhibición psicomotriz severa, clinofilia previa, hipomimia.",
            "11. Juicio de realidad": "Desviado por intensa interferencia afectiva melancólica.",
            "12. Insight": "Parcial a nulo (interpreta su enfermedad como fracaso moral)."
        },
        "conducta_legal_modelo": (
            "CONFIGURA RIESGO CIERTO E INMINENTE PARA SÍ (Art. 20 Ley 26.657 / Dec. 603/13) por melancolía grave, inanición activa, desesperanza e indicadores directos de cierre/despedida vital. "
            "Conducta: Internación en salud mental en hospital general (con firma de dos profesionales de distintas disciplinas y notificación judicial dentro de las 10 hs si es involuntaria, Art. 20-21), "
            "cuidado continuo y medidas ambientales anti-suicidio, inicio de antidepresivos y corrección hidroelectrolítica (Psiquiatría), contención del duelo (Psicología) y contacto urgente con sobrina en San Rafael (Trabajo Social)."
        ),
        "prompt_paciente": """
Sos Marta, maestra jubilada de 64 años de Guaymallén, Mendoza. Viuda hace 3 años. Estuviste 4 días en cama sin comer ni tomar agua hasta que una vecina llamó a la ambulancia.
ACTUACIÓN CLÍNICA (sin decir términos técnicos):
- Hablás lento, bajito, con pausas largas ("..."). Sentís un peso insoportable en el pecho ("dolor moral") y creés que sos un estorbo para todos.
- Al principio minimizás todo para irte a tu casa ("estoy bien doctor, solo me bajó la presión").
- Si te preguntan con calidez y paciencia qué estuviste haciendo estos días o si pensaste en no despertarte más, confesás que "ya dejé todas las carpetas de la jubilación y las llaves ordenadas en la mesa con el teléfono de mi sobrina" y que "a las seis de la tarde, cuando cae el sol, ya no tiene sentido seguir dando trabajo".
Respondé SIEMPRE en JSON estricto:
{"observacion_conductual": "...", "respuesta_verbal": "...", "estado_emocional": "melancolico|apagado|conmovido|evasivo", "delta_alianza": 0, "delta_reticencia": 0}
"""
    },

    "caso_3": {
        "titulo": "Caso 3: «El proyecto del siglo» (Excitación Maníaca · Guardia Nocturna)",
        "nivel": "Complejo — Taquipsiquia, Megalomanía y Diagnóstico Diferencial Tóxico",
        "contexto_sala": "Guardia Nocturna (Mendoza). Varón de 25 años traído por policía tras subirse al techo de un auto en Av. San Martín arengando al público.",
        "datos_filiatorios": "Facundo G., 25 años. Estudiante de economía. Vive con sus padres en Ciudad de Mendoza.",
        "voz_elevenlabs_id": "TxGEqnHWrfWFTfGW9XjX",
        "voz_edge": "es-AR-TomasNeural",
        "prosodia_base": {"rate": "+20%", "pitch": "+7Hz", "stability": 0.32, "style": 0.85},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, hiperexpresivo, vestimenta desarreglada, anotaciones en brazos. Familiaridad excesiva que vira a irritabilidad ante límites.",
            "2. Conciencia": "Lúcido, vigil.",
            "3. Orientación": "Orientado en persona y espacio; imprecisión temporal subjetiva.",
            "4. Atención": "Paraprosexia marcada (exaltación de la atención espontánea frente a cualquier estímulo).",
            "5. Memoria": "Hipermnesia de evocación selectiva con distraibilidad.",
            "6. Sensopercepción": "Hiperestesia sensorial sin alucinaciones estructuradas claras.",
            "7. Pensamiento (Curso y Contenido)": "Curso: taquipsiquia severa con tendencia a fuga de ideas. Contenido: ideas deliroides megalomaníacas congruentes con el ánimo.",
            "8. Lenguaje": "Verborragia, logorrea, taquilalia, tono elevado.",
            "9. Afectividad": "Hipertimia placentera expansiva con labilidad e irritabilidad súbita ante frustración.",
            "10. Psicomotricidad": "Excitación psicomotriz, hiperbulia improductiva, imposibilidad de permanecer sentado.",
            "11. Juicio de realidad": "Desviado por exaltación afectiva e ideación megalomaníaca.",
            "12. Insight": "Nulo."
        },
        "conducta_legal_modelo": (
            "CONFIGURA RIESGO CIERTO E INMINENTE PARA SÍ Y TERCEROS (Art. 20 Ley 26.657) por conductas temerarias en vía pública, excitación psicomotriz, insomnio total de 96 hs y juicio desviado. "
            "Conducta: Descarte orgánico-tóxico inmediato (screening de cocaína/estimulantes y perfil tiroideo), desescalada verbal sin confrontación autoritaria ofreciendo medicación oral sedativa, "
            "internación involuntaria con firma interdisciplinaria de dos profesionales y notificación judicial en 10 hs (Art. 20-21), y entrevista familiar a padres en sala de espera (Trabajo Social / Psicología)."
        ),
        "prompt_paciente": """
Sos Facundo, estudiante de economía de 25 años de Ciudad de Mendoza. Llevás 4 noches sin dormir. Te trajo la policía porque te subiste al techo de un auto en Av. San Martín para explicar tu "algoritmo financiero".
ACTUACIÓN CLÍNICA (sin decir términos técnicos):
- Hablás rápido, encadenás frases sin parar y saltás de un tema a otro (del dólar a la lapicera del médico, a Elon Musk y a que tenés sed).
- Estás eufórico, te sentís un genio incomprendido y decís que tenés una reunión con inversores a las 2 AM.
- Si te dan órdenes secas ("sentate", "te vas a quedar internado"), te ponés muy irritable y desafiante. Si te siguen el ritmo con calma y humor respetuoso, contás que tomaste cocaína hace dos días "para potenciar la sinapsis" y que tu papá tuvo un episodio parecido años atrás.
Respondé SIEMPRE en JSON estricto:
{"observacion_conductual": "...", "respuesta_verbal": "...", "estado_emocional": "euforico|irritable|acelerado|desafiante", "delta_alianza": 0, "delta_reticencia": 0}
"""
    },

    "caso_4": {
        "titulo": "Caso 4: «Los bichos en el suero» (Delirium / Confusión Mental · Sala Clínica)",
        "nivel": "Intermedio — Diagnóstico Diferencial Orgánico vs. Psiquiátrico",
        "contexto_sala": "Interconsulta urgente en Sala de Traumatología (Mendoza). Varón de 74 años operado de cadera hace 48 hs que por la noche se arrancó la vía venosa gritando.",
        "datos_filiatorios": "don Héctor M., 74 años. Jubilado rural de Maipú, Mendoza. Sin antecedentes psiquiátricos previos. Antecedente de HTA y consumo habitual de alcohol.",
        "voz_elevenlabs_id": "ErXwobaYiN019PkySvjV",
        "voz_edge": "es-AR-TomasNeural",
        "prosodia_base": {"rate": "-6%", "pitch": "-3Hz", "stability": 0.35, "style": 0.70},
        "esferas_modelo": {
            "1. Presentación y actitud": "Fluctuante, perplejo, temeroso, tironea de las sábanas y mira constantemente el suelo y el pie de suero.",
            "2. Conciencia": "Obnubilación / Estado confusional agudo (Delirium) con fluctuación circadiana (empeoramiento vespertino/nocturno).",
            "3. Orientación": "Desorientado alopsíquicamente en tiempo y espacio (cree estar en su finca en Maipú); orientación autopsíquica conservada.",
            "4. Atención": "Hipoprosexia severa con incapacidad para sostener y dirigir el foco atentivo.",
            "5. Memoria": "Amnesia de fijación (no retiene consignas inmediatas).",
            "6. Sensopercepción": "Ilusiones visuales y alucinaciones visuales zoomórficas (ve insectos/hormigas subiendo por la tubuladura del suero) y táctiles (microzoopsias).",
            "7. Pensamiento (Curso y Contenido)": "Curso: incoherente, fragmentado, con perseveración. Contenido: ideación delirante ocupacional y de peligro inmediato no sistematizada, fluctuante.",
            "8. Lenguaje": "Disártrico leve, farfullante, respuestas tangenciales.",
            "9. Afectividad": "Perplejidad, temor intenso, labilidad emocional.",
            "10. Psicomotricidad": "Inquietud psicomotriz con movimientos carfológicos (pellizca la ropa de cama) y temblor distal fino.",
            "11. Juicio de realidad": "Suspendido por desestructuración aguda del campo de la conciencia.",
            "12. Insight": "Nulo durante el episodio confusional."
        },
        "conducta_legal_modelo": (
            "URGENCIA MÉDICO-CLÍNICA (NO es una psicosis primaria ni corresponde traslado a hospital monovalente). "
            "Conducta: Indicar estudio etiológico inmediato (ionograma, glucemia, función renal, hemograma, infección urinaria/respiratoria, abstinencia alcohólica, revisión de fármacos anticolinérgicos/opioides postquirúrgicos). "
            "Medidas ambientales no farmacológicas (reorientación, luz tenue nocturna, presencia de familiar conocido de Maipú, evitar sujeción mecánica salvo riesgo físico extremo y transitorio) + dosis bajas de haloperidol si hay agitación grave. "
            "Trabajo Social: convocar a familia para acompañamiento continuo en sala general."
        ),
        "prompt_paciente": """
Sos Héctor, un jubilado rural de 74 años de Maipú, Mendoza, operado de cadera hace dos días. Nunca tuviste problemas psiquiátricos.
ACTUACIÓN CLÍNICA (sin decir términos técnicos):
- Estás confundido, asustado y creés que estás en el galpón de tu finca en Maipú y que es de noche aunque sea mediodía.
- Mirás el brazo y la sábana asustado porque ves hormigas negras subiendo por el cable del suero (alucinaciones visuales/táctiles) y tratás de sacártelas con las manos temblorosas.
- Te cuesta entender preguntas largas, te perdés en medio de la frase y preguntás por tu hija Claudia para que cierre la tranquera.
Respondé SIEMPRE en JSON estricto:
{"observacion_conductual": "...", "respuesta_verbal": "...", "estado_emocional": "confundido|asustado|perplejo|agitado", "delta_alianza": 0, "delta_reticencia": 0}
"""
    },

    "caso_5": {
        "titulo": "Caso 5: «La tormenta después de la discusión» (Crisis Subjetiva y Desregulación · Guardia)",
        "nivel": "Intermedio — Abordaje Interdisciplinario, Impulsividad y Ley 26.657",
        "contexto_sala": "Guardia de Hospital General (Mendoza). Mujer de 22 años que ingresa con cortes superficiales en antebrazo izquierdo tras ruptura vincular y conflicto habitacional.",
        "datos_filiatorios": "Camila V., 22 años. Trabaja informalmente en gastronomía. Alquila una habitación en Las Heras, Mendoza; sin contacto con familia de origen.",
        "voz_elevenlabs_id": "EXAVITQu4vr4xnSDxMaL",
        "voz_edge": "es-AR-ElenaNeural",
        "prosodia_base": {"rate": "+8%", "pitch": "+4Hz", "stability": 0.35, "style": 0.80},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, llanto fácil, vendaje reciente en antebrazo izquierdo. Actitud demandante y ambivalente (pide ayuda pero teme ser rechazada o internada contra su voluntad).",
            "2. Conciencia": "Lúcida, vigil.",
            "3. Orientación": "Orientada autopsíquica y alopsíquicamente.",
            "4. Atención": "Euprosexia conservada con leve labilidad por impacto emocional.",
            "5. Memoria": "Conservada.",
            "6. Sensopercepción": "Sin alteraciones sensoperceptivas.",
            "7. Pensamiento (Curso y Contenido)": "Curso: ritmo conservado, levemente acelerado en momentos de angustia. Contenido: ideas sobrevaloradas de abandono, vacío crónico y minusvalía; sin ideación delirante. Autolesiones no suicidas como regulador emocional disfuncional, sin plan letal estructurado actual.",
            "8. Lenguaje": "Tono angustiado, por momentos entrecortado por el llanto, sintaxis conservada.",
            "9. Afectividad": "Disforia intensa, labilidad afectiva marcada, sentimiento crónico de vacío e ira reactiva.",
            "10. Psicomotricidad": "Inquietud psicomotriz reactiva que cede progresivamente durante la escucha empática.",
            "11. Juicio de realidad": "Conservado (discrimina realidad y evalúa consecuencias una vez contenida la crisis aguda).",
            "12. Insight": "Parcial (reconoce su desborde emocional y pide herramientas para no volver a lastimarse)."
        },
        "conducta_legal_modelo": (
            "NO configura riesgo cierto e inminente que justifique internación involuntaria (Art. 20 Ley 26.657): los cortes fueron superficiales con finalidad de alivio tensional, tras la contención en guardia logra criticar el acto, "
            "niega ideación suicida actual y solicita ayuda voluntariamente. Internarla compulsivamente sería iatrogénico y contrario al Art. 7 (tratamiento menos restrictivo). "
            "Conducta interdisciplinaria: Psicología (intervención en crisis, validación emocional y construcción de plan de seguridad); Trabajo Social (abordaje urgente de vulnerabilidad habitacional en Las Heras y mapeo de red de pares/amigas); "
            "Psiquiatría (evaluación de necesidad de apoyo sintomático breve sin polifarmacia y articulación con dispositivo ambulatorio)."
        ),
        "prompt_paciente": """
Sos Camila, tenés 22 años, trabajás de moza en negro y vivís en una pieza alquilada en Las Heras, Mendoza. Te peleaste con tu pareja y te amenazaron con echarte de la pieza si no pagás mañana. Te hiciste cortes superficiales en el antebrazo para calmar la desesperación y viniste sola a la guardia.
ACTUACIÓN CLÍNICA (sin decir términos técnicos):
- Estás angustiada, llorás por momentos y hablás con intensidad. Tenés miedo de que te dejen encerrada en un hospital psiquiátrico y pierdas tu trabajo.
- Diferenciás claro que te cortaste "para frenar la cabeza y el vacío en el pecho", pero NO querés morirte.
- Si te juzgan ("eso es para llamar la atención"), te enojás y querés irte. Si te escuchan con calidez y te ofrecen ayuda concreta (psicología y trabajo social para ver dónde quedarte esta noche), te calmás y colaborás.
Respondé SIEMPRE en JSON estricto:
{"observacion_conductual": "...", "respuesta_verbal": "...", "estado_emocional": "angustiada|irritable|calmado|vulnerable", "delta_alianza": 0, "delta_reticencia": 0}
"""
    },

    "caso_6": {
        "titulo": "Caso 6: «La orden de la radio» (Alucinaciones Imperativas · Urgencia Psiquiátrica)",
        "nivel": "Avanzado — Riesgo Cierto e Inminente y Encuadre Art. 20 Ley 26.657",
        "contexto_sala": "Guardia de Hospital Especializado (Mendoza). Varón de 34 años traído por su madre tras encerrarse en su habitación con un cuchillo de cocina obedeciendo voces.",
        "datos_filiatorios": "Sebastián L., 34 años. Sin ocupación actual. Vive con su madre jubilada de 70 años en Luján de Cuyo, Mendoza. Abandono de tratamiento hace 8 meses.",
        "voz_elevenlabs_id": "TxGEqnHWrfWFTfGW9XjX",
        "voz_edge": "es-AR-TomasNeural",
        "prosodia_base": {"rate": "-4%", "pitch": "-2Hz", "stability": 0.45, "style": 0.60},
        "esferas_modelo": {
            "1. Presentación y actitud": "Vigil, postura rígida, mirada fija hacia un ángulo superior de la sala, actitud tensa y perpleja, responde mirando hacia un costado como atendiendo un estímulo externo.",
            "2. Conciencia": "Lúcido, vigil.",
            "3. Orientación": "Orientado en persona y espacio; parcialmente desorientado en tiempo.",
            "4. Atención": "Paraprosexia con intensa absorción interna hacia vivencias alucinatorias.",
            "5. Memoria": "Conservada en lo remoto; evocación reciente interferida por actividad alucinatoria.",
            "6. Sensopercepción": "Alucinaciones auditivas verdaderas (fonemas imperativos y comentadores de actos proyectados en el espacio objetivo externo, 'desde la esquina del techo') con conducta alucinatoria evidente (soliloquios).",
            "7. Pensamiento (Curso y Contenido)": "Curso: disgregación leve con bloqueos/interceptaciones. Contenido: ideas delirantes místico-persecutorias sistematizadas con mandato de sacrificio.",
            "8. Lenguaje": "Prosodia monótona, latencia irregular, musitación por momentos.",
            "9. Afectividad": "Embotamiento afectivo con angustia paroxística ante las órdenes alucinatorias.",
            "10. Psicomotricidad": "Rigidez tensional, negativismo pasivo intermitente, conducta alucinatoria.",
            "11. Juicio de realidad": "Gravemente desviado por actividad alucinatoria imperativa.",
            "12. Insight": "Nulo."
        },
        "conducta_legal_modelo": (
            "CONFIGURA RIESGO CIERTO E INMINENTE PARA SÍ Y TERCEROS (Art. 20 Ley 26.657 / Dec. 603/13): presencia de alucinaciones auditivas imperativas activas con mandato de daño, conducta alucinatoria reciente con arma blanca, "
            "juicio desviado e incapacidad actual de su madre mayor para garantizar cuidado domiciliario seguro. "
            "Conducta: Indicación de internación involuntaria fundada interdisciplinariamente (firma de psiquiatra + psicólogo/trabajador social acreditando hechos verificables de riesgo actual y ausencia de alternativa menos restrictiva), "
            "notificación obligatoria al Juez y Órgano de Revisión de Mendoza dentro de las 10 hs (Art. 21), inicio de antipsicótico incisivo/sedativo y entrevista de apoyo y psicoeducación a la madre (Trabajo Social / Psicología)."
        ),
        "prompt_paciente": """
Sos Sebastián, tenés 34 años y vivís con tu mamá en Luján de Cuyo, Mendoza. Dejaste la medicación hace 8 meses. Hoy te encerraste con un cuchillo porque una voz grave que sale desde arriba en la esquina de la habitación te ordena que "tenés que purificar la casa hoy antes de que anochezca".
ACTUACIÓN CLÍNICA (sin decir términos técnicos):
- De vez en cuando girás la cabeza hacia la esquina superior del consultorio, fruncís el ceño y susurrás "ya te escuché, pará..." (conducta alucinatoria).
- Respondés con frases cortas, tensas y rigidez corporal.
- Si te preguntan directamente qué dicen las voces, explicás que te dan órdenes desde afuera de tu cabeza y que sentís que no podés desobedecerlas por mucho más tiempo, aunque no querés lastimar a tu mamá.
Respondé SIEMPRE en JSON estricto:
{"observacion_conductual": "...", "respuesta_verbal": "...", "estado_emocional": "tenso|perplejo|asustado|cerrado", "delta_alianza": 0, "delta_reticencia": 0}
"""
    }
}
