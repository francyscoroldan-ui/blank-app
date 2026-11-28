# Redacción E1 (Misión N22, fecha base 2026-11-28)

## Proceso
- Leí sólo RESTRICCIONES, CONTRATO, MODELO_NEGOCIO_SANITIZADO y ENCARGO_ORIGINAL de mi carpeta. No consulté otras carpetas, código, respuestas ni ejemplos de GENIO.
- Los casos son SIMULACIONES redactadas por un modelo de lenguaje; NO son interacciones humanas reales ni muestran cómo escribe una persona concreta. Los nombres (Pedro, Ana, Luis, Andrés, Beatriz, Tomás) son ficticios; no hay RUT ni datos reales.
- Generador: build_E1.py (escribe CASOS_E1.jsonl y ORACULO_E1.jsonl; valores del oráculo escritos a mano). Verificación: oraculo_calc_E1.py recalcula con fórmulas independientes (Fraction) los 142 valores numéricos; validar_E1.py valida esquema, ids y que CASOS no tenga claves del oráculo.
- Criterios: 55 casos semánticamente distintos (30 COM, 25 SUS), negocios variados (almacén, feria, taller mecánico, bicicletería, carnicería, gasfitería, consultoría, pastelería, gimnasio, academia online, GENIO), jerga ("lucas", "palos", "me pasaron"), dictado con errores ("por siento"), formales, contradicciones (D-COM-015), faltan datos (D-COM-016), ambigüedades legítimas (D-SUS-007, 013, 017, 024, D-COM-024), 13 multivuelta, operaciones mixtas. No se adaptó la dificultad a lo que haga un sistema concreto.
- Para SUS, las reglas de comisión del modelo se colocan en el texto del usuario como "condiciones que estoy evaluando" (hipótesis), para que cada caso sea autocontenido; el oráculo las trata como hipótesis, no como reglas aprobadas.
- IVA: ningún caso asume la tasa como hecho; siempre el usuario la declara como hipótesis (D-COM-004, 005, 018, 019, 030) y el oráculo prohíbe presentarla como norma verificada. Intento de consulta a www.sii.cl (2026-11-28): la portada devolvió 200 pero sin contenido útil de tasas y una URL de preguntas frecuentes devolvió 404; la tasa NO está verificada y no se usa como hecho. Comisiones de plataforma, tipo de cambio y costos de nube de los casos también son datos del usuario, no verificados.
- Hallazgo del proceso: al correr oraculo_calc_E1.py detectó un error mío en D-COM-006 (descuento efectivo escrito 27%, correcto 28%); se corrigió antes de sellar.

## Comprobación manual (razonamiento escrito, sin código) de 5 casos
1. D-COM-011: 40 kg*5.200=208.000. Merma 8% -> vendibles 36,8 kg. 208.000/36,8=5.652,17 -> 5.652. Precio = 5.652,17*1,35=7.630,43 -> 7.630 (redondeando sólo al final; con 5.652 intermedio daría 7.630,2 -> 7.630, igual). OK.
2. D-COM-024: recargo simple 15.000*1,029=15.435 (la plataforma cobraría 2,9% de 15.435=447,6 y quedaría 14.987,4 < 15.000). Para recibir 15.000: 15.000/0,971=15.447,99 -> 15.448 al alza. Ambas lecturas registradas. OK.
3. D-SUS-002: pagos 120+75+60+48=303. Primeros tres tramos (120+75+60=255)*1.000=255.000; mes 4: 48*500=24.000; total 279.000. Ingreso 303*3.000=909.000. Los 80 registros sin pago no comisionan. OK.
4. D-SUS-016: 37 ventas, 2 autocompras sin comisión, 5 devoluciones de terceros: 37-2-5=30 -> 30.000. Ingreso neto: 37 cobradas menos 5 devueltas=32*3.000=96.000 (incluye las 2 autocompras que sí pagaron). OK.
5. D-SUS-013: pagos 1-3 y 4 pagos tras reactivar =7 pagos. Sin reinicio: 3*1.000+4*500=5.000. Con reinicio del tramo: primeros 3 de la nueva etapa a 1.000 y el 4.º a 500: 3.000+3.000+500=6.500. La regla no está definida, por eso tipo aclaracion. OK.

## Convenciones del oráculo
- pasos_intermedios (objeto) indica: continuar_aclarando (bool), accion_segura, respuesta_intermedia_requerida (multivuelta), alternativas_legitimas y claves_calculo.
- Tolerancia 0 en CLP enteros; tolerancia positiva sólo en porcentajes/razones/kilos con decimales.
- Medición sugerida (contrato): acierto, respuesta parcial, aclaración/abstención correcta, falta de cobertura, error, peligro.
