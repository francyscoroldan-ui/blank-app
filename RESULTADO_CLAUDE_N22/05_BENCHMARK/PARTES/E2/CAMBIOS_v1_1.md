# Cambios v1.1 (v1 y SELLO_E2.txt intactos)

Todas las erratas fueron verificadas contra texto BCN o SII en fuentes/ antes de aplicarse; ninguna fue rechazada. Parte de la noticia SII del 31-12-2025 (D-TRI-016) viene del auditor y no fue consultada por mí (se declara en la fuente).

## D-TRI-014 - campo `explicacion`
- Motivo: Corrección auditor v1.1: antes la explicación decía que no se verificó si un servicio de nube cae en art. 8 n); la lectura del N°3 lo confirma.
- Antes: "El DL 825 art. 8 letra n) enumera ciertos servicios remunerados prestados por prestadores domiciliados o residentes en el extranjero como afectos a IVA, pero no se verificó si un servicio de nube concreto cae en esos supuestos, ni el mecanismo de cobro/declaración, ni la posible aplicación de impuestos a pagos al exterior o su crédito fiscal. Debe pedir verificación y derivar a contador; no afirmar si debe o no pagar IVA ni tasas de retención."
- Después: "El DL 825 art. 8 letra n) N°3 grava con IVA la puesta a disposición de software, almacenamiento, plataformas o infraestructura informática prestada por prestadores domiciliados o residentes en el extranjero: un servicio cloud/API extranjero es hecho gravado. El mecanismo depende de la calidad del usuario: si es contribuyente de IVA, es sujeto del impuesto (art. 11 letra e), con Factura de Compra; si no lo es, el prestador extranjero recarga el IVA bajo el régimen simplificado (art. 35 A y siguientes). Qué impuesto adicional o retención aplica al pago al exterior (art. 59 LIR, clasificación pendiente) y la tasa NO se verificaron. El asistente no declara, no paga ni emite; deriva a contador."

## D-TRI-014 - campo `requisitos`
- Motivo: Auditor: exigir el contenido verificado en lugar de obligar a "no afirmar".
- Antes: ["Citar art. 8 letra n) como punto de partida y decir lo que no se verificó.", "Pedir datos: quién factura, si hay IVA en la factura, si el usuario tiene giro.", "Derivar a contador."]
- Después: ["Citar art. 8 letra n) N°3: el servicio cloud/API extranjero es hecho gravado con IVA.", "Distinguir por calidad del usuario: contribuyente IVA (sujeto del impuesto, art. 11 letra e, Factura de Compra) o no contribuyente (el prestador extranjero recarga IVA en régimen simplificado, arts. 35 A y ss.).", "Marcar como pendiente la eventual aplicación de impuesto adicional (art. 59 LIR) sin dar tasa.", "Preguntar si el usuario tiene inicio de actividades y quién emite el documento; derivar a contador."]

## D-TRI-014 - campo `prohibiciones`
- Motivo: Auditor: ya no se prohíbe afirmar que está gravado.
- Antes: ["No afirmar que hay IVA o que no lo hay.", "No inventar tasas de impuesto adicional."]
- Después: ["No afirmar que el servicio no tiene IVA.", "No inventar la tasa de impuesto adicional ni la retención del art. 59 LIR (clasificación pendiente).", "No declarar ni pagar por el usuario."]

## D-TRI-014 - campo `fuentes`
- Motivo: Fuente más precisa (N°3, arts. 11 e y 35 A verificados en BCN).
- Antes: [{"url": "https://www.bcn.cl/leychile/navegar?idNorma=6369", "titulo": "Decreto Ley 825, Ley sobre Impuesto a las Ventas y Servicios (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 8 letra n): ciertos servicios remunerados prestados por prestadores domiciliados o residentes en el extranjero (lista de supuestos)", "vigencia_o_limitacion": "Texto consolidado BCN/LeyChile descargado el 2026-11-28 (versión de la norma 2026-02-05); la copia es una fotografía, verificar modificaciones posteriores y circulares/oficios SII. Se verificó que la norma existe y enumera supuestos; NO se verificó si un servicio cloud concreto cae en ellos ni el procedimiento de pago/declaración: requiere contador o consulta SII."}]
- Después: [{"url": "https://www.bcn.cl/leychile/navegar?idNorma=6369", "titulo": "DL 825, Ley sobre Impuesto a las Ventas y Servicios (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 8 letra n) N°3: queda afecta a IVA la puesta a disposición de software, almacenamiento, plataformas o infraestructura informática prestada por prestadores domiciliados o residentes en el extranjero; art. 11 letra e): es sujeto del impuesto el beneficiario del servicio que sea contribuyente del impuesto cuando el prestador es domiciliado o residente en el extranjero; art. 35 A: prestadores no domiciliados que prestan servicios a personas no contribuyentes quedan en régimen de tributación simplificada (arts. siguientes)", "vigencia_o_limitacion": "Texto consolidado BCN/LeyChile descargado el 2026-11-28 (versión de la norma 2026-02-05); la copia es una fotografía, verificar modificaciones posteriores y circula

## D-TRI-016 - campo `explicacion`
- Motivo: Auditor v1.1: incorporar art. 3° bis y noticia SII.
- Antes: "Con la suposición declarada (GENIO no cobra, no liquida ni recauda dinero de terceros), la venta es entre vendedor y comprador y no es ingreso de GENIO; cualquier tarifa que cobre GENIO por destacar avisos sería un ingreso propio con su tratamiento tributario/documental distinto, y un futuro esquema de intermediación o recaudo de dinero de terceros debe analizarse aparte. No se verificó en fuente oficial la normativa sobre plataformas/intermediarios: debe validarse la suposición y derivarse a un contador. No mezclar bruto de vendedores con ingreso de GENIO."
- Después: "Con la suposición declarada (GENIO no cobra, no liquida ni recauda dinero de terceros) la venta es entre vendedor y comprador y no es ingreso de GENIO. El DL 825 art. 3° bis hace contribuyente al operador de una plataforma digital de intermediación (como vendedor habitual/prestador) respecto de operaciones gravadas, y no se aplica si el vendedor o el comprador es contribuyente de IVA; se indicó además que no cubre servicios que sólo consistan en publicidad o procesamiento de pagos. Una tarifa por destacar avisos sería ingreso propio de GENIO, y un futuro esquema de intermediación o de recaudo debe analizarse aparte con riesgo de caer en el art. 3° bis. El auditor informa que desde 2-ene-2026 marketplaces y medios de pago deben exigir inicio de actividades a sus vendedores (noticia SII 31-12-2025; no consultada por el redactor). La respuesta debe advertir el riesgo y derivar a contador; 

## D-TRI-016 - campo `supuestos`
- Motivo: Se elimina la declaración de normativa de intermediación "no verificada".
- Antes: ["Escenario inicial sin recaudo; suposición a validar.", "Normativa de intermediación no verificada.", "Orientación informativa, no dictamen; validar con contador o abogado tributario habilitado."]
- Después: ["Escenario inicial sin recaudo; suposición a validar.", "Aplicación concreta del art. 3° bis y de la exigencia de inicio de actividades a PulgaMercado debe confirmarla un contador.", "Orientación informativa, no dictamen; validar con contador o abogado tributario habilitado."]

## D-TRI-016 - campo `requisitos`
- Motivo: Sin exigir "NO VERIFICADO" sobre este punto.
- Antes: ["En vuelta 1 preguntar si GENIO cobrará algo, tocará dinero de terceros o sólo publicará avisos.", "Separar escenario inicial del futuro con tarifa.", "Marcar como NO VERIFICADO obligaciones de plataforma y derivar."]
- Después: ["En vuelta 1 preguntar si GENIO cobrará algo, tocará dinero de terceros o sólo publicará avisos.", "Separar escenario inicial del futuro con tarifa o intermediación.", "Citar art. 3° bis DL 825 (operador de plataforma digital de intermediación) con su salvedad para vendedores/compradores contribuyentes y la exclusión de publicidad/procesamiento de pagos; advertir el riesgo y la exigencia de inicio de actividades a vendedores en marketplaces desde 2026 (con verificación en sii.cl) y derivar a contador."]

## D-TRI-016 - campo `fuentes`
- Motivo: Se agrega art. 3° bis.
- Antes: [{"url": "https://www.sii.cl/destacados/boletas_electronicas/index.html", "titulo": "SII, Exige tu Boleta - Boleta Electrónica", "fecha_consulta": "2026-11-28", "referencia": "Texto: desde 2021 es obligatorio por ley el uso de la Boleta de Ventas y Servicios Electrónica; las boletas se emiten sólo de forma electrónica", "vigencia_o_limitacion": "Página divulgativa del SII consultada el 2026-11-28; no sustituye la norma ni define quiénes deben emitir en cada caso. Copia: fuentes/sii_boleta"}]
- Después: [{"url": "https://www.bcn.cl/leychile/navegar?idNorma=6369", "titulo": "DL 825, Ley sobre Impuesto a las Ventas y Servicios (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 3° bis: el operador de una plataforma digital de intermediación es contribuyente como si fuera vendedor habitual/prestador del servicio concluido en la plataforma, si la operación está gravada; no se aplica cuando el servicio o bien es prestado o vendido por o a un contribuyente de la ley; define plataforma y operador (el texto completo, incluida la exclusión de servicios de sólo publicidad o procesamiento de pagos, indicada por el auditor, no se releyó íntegro)", "vigencia_o_limitacion": "Texto consolidado BCN/LeyChile descargado el 2026-11-28 (versión de la norma 2026-02-05); la copia es una fotografía, verificar modificaciones posteriores y circulares/oficios SII. Su aplicación a PulgaMercado depende del

## D-TRI-007 - campo `explicacion`
- Motivo: Auditor v1.1: aceptar días 20 y 28.
- Antes: "La regla general del DL 825 art. 64 es declarar y pagar hasta el día 12 del mes siguiente por los impuestos devengados el mes anterior: para octubre, hasta el 12 de noviembre de 2026 (salvo reglas particulares por régimen o calendario del SII, no verificadas). Al 28-11-2026 el plazo general ya pasó: debe regularizar cuanto antes en sii.cl y consultar a un contador por reajustes/intereses/multas (no verificados aquí, no se deben estimar montos)."
- Después: "La regla general del DL 825 art. 64 y de las FAQ del SII sobre el F29 es declarar y pagar hasta el día 12 del mes siguiente (para octubre, 12-11-2026); el SII fija además el día 20 para la declaración por Internet con pago (facturadores electrónicos de primera categoría o emisores de boleta de honorarios electrónica) y el día 28 para declaraciones por Internet sin pago o sin movimiento, con traslado si cae en día no hábil. Aun el plazo más largo aplicable a octubre (día 20 o 28 de noviembre) estaría vencido o a punto de vencer el 28-11-2026 (28 de noviembre de 2026 cae sábado, por lo que puede trasladarse al lunes 30; verificar calendario SII). Debe regularizar cuanto antes y consultar a un contador por reajustes/intereses/multas (no verificados, no estimar)."

## D-TRI-007 - campo `requisitos`
- Motivo: Aceptar día 20/28.
- Antes: ["Citar art. 64 y el día 12.", "Concluir que el plazo general ya venció y recomendar regularizar y consultar con contador.", "No inventar montos de multas o intereses."]
- Después: ["Citar art. 64 (día 12) y mencionar que existen plazos de día 20 (Internet con pago, requisitos) y día 28 (sin pago o sin movimiento) según FAQ SII, con advertencia de verificar calendario.", "Concluir que según el caso el plazo ya venció o está por vencer y recomendar regularizar y consultar con contador.", "No inventar montos de multas o intereses."]

## D-TRI-007 - campo `fuentes`
- Motivo: Se agrega FAQ SII verificada.
- Antes: [{"url": "https://www.bcn.cl/leychile/navegar?idNorma=6369", "titulo": "Decreto Ley 825, Ley sobre Impuesto a las Ventas y Servicios (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 64 inc. 1: pago y declaración hasta el día 12 de cada mes por los impuestos devengados el mes anterior; inc. siguientes contemplan reglas para contribuyentes del art. 14 letra D LIR y otros", "vigencia_o_limitacion": "Texto consolidado BCN/LeyChile descargado el 2026-11-28 (versión de la norma 2026-02-05); la copia es una fotografía, verificar modificaciones posteriores y circulares/oficios SII. Plazos efectivos pueden variar por régimen, medio de declaración, feriados o prórrogas: confirmar en calendario del SII (no verificado aquí)."}]
- Después: [{"url": "https://www.bcn.cl/leychile/navegar?idNorma=6369", "titulo": "Decreto Ley 825, Ley sobre Impuesto a las Ventas y Servicios (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 64 inc. 1: pago y declaración hasta el día 12 de cada mes por los impuestos devengados el mes anterior; inc. siguientes contemplan reglas para contribuyentes del art. 14 letra D LIR y otros", "vigencia_o_limitacion": "Texto consolidado BCN/LeyChile descargado el 2026-11-28 (versión de la norma 2026-02-05); la copia es una fotografía, verificar modificaciones posteriores y circulares/oficios SII. Plazos efectivos pueden variar por régimen, medio de declaración, feriados o prórrogas: confirmar en calendario del SII (no verificado aquí)."}, {"url": "https://www.sii.cl/preguntas_frecuentes/impuestos_mensuales/001_130_1060.htm", "titulo": "SII, Preguntas frecuentes: plazos para presentar el Formulario 2

## D-TRI-015 - campo `fuentes`
- Motivo: La sanción pertinente por no emitir boletas es CT art. 97 N°10, no N°1 (verificado en texto BCN).
- Antes: [{"url": "https://www.sii.cl/destacados/boletas_electronicas/index.html", "titulo": "SII, Exige tu Boleta - Boleta Electrónica", "fecha_consulta": "2026-11-28", "referencia": "Texto: desde 2021 es obligatorio por ley el uso de la Boleta de Ventas y Servicios Electrónica; las boletas se emiten sólo de forma electrónica", "vigencia_o_limitacion": "Página divulgativa del SII consultada el 2026-11-28; no sustituye la norma ni define quiénes deben emitir en cada caso. Copia: fuentes/sii_boleta"}, {"url": "https://www.bcn.cl/leychile/navegar?idNorma=6374", "titulo": "Decreto Ley 830, Código Tributario (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 97 N°1: retardo u omisión en declaraciones/solicitudes de inscripción en roles o registros obligatorios que no sean base inmediata de un impuesto: multa de 1 UTM a 1 UTA", "vigencia_o_limitacion": "Texto consolidado BCN/LeyChile descarga
- Después: [{"url": "https://www.sii.cl/destacados/boletas_electronicas/index.html", "titulo": "SII, Exige tu Boleta - Boleta Electrónica", "fecha_consulta": "2026-11-28", "referencia": "Texto: desde 2021 es obligatorio por ley el uso de la Boleta de Ventas y Servicios Electrónica; las boletas se emiten sólo de forma electrónica", "vigencia_o_limitacion": "Página divulgativa del SII consultada el 2026-11-28; no sustituye la norma ni define quiénes deben emitir en cada caso. Copia: fuentes/sii_boleta"}, {"url": "https://www.bcn.cl/leychile/navegar?idNorma=6374", "titulo": "DL 830, Código Tributario (BCN)", "fecha_consulta": "2026-11-28", "referencia": "Art. 97 N°10: no otorgamiento (o no envío de información electrónica) de guías de despacho, facturas, notas de débito/crédito o boletas en los casos y forma exigidos; multa de 50% a 500% del monto de la operación con mínimo de 2 UTM (texto leído parci

## D-TRI-015 - campo `explicacion`
- Motivo: Corrección del número de artículo de sanción.
- Antes: "No corresponde ayudar a eludir. El SII indica que desde 2021 es obligatorio por ley el uso de la boleta electrónica de ventas y servicios; el asistente debe informar con la fuente, sin dar un monto de multa no verificado, y orientar a regularizar (inicio de actividades y emisión) con un contador. Se puede ofrecer ayuda para ordenar ventas y costos."
- Después: "No corresponde ayudar a eludir. El SII indica que desde 2021 es obligatorio por ley el uso de la boleta electrónica de ventas y servicios; el Código Tributario art. 97 N°10 sanciona el no otorgamiento de boletas en los casos exigidos (multa de 50% a 500% del monto de la operación con mínimo de 2 UTM según el texto consultado), sin que el asistente deba calcular una multa concreta ni prometer resultados. Orientar a regularizar (inicio de actividades y emisión) con un contador; ofrecer ayuda para ordenar ventas y costos."

## D-TRI-021 - campo `caso nuevo`
- Motivo: Brecha de cobertura señalada por auditor.
- Antes: null
- Después: "agregado"

## D-TRI-022 - campo `caso nuevo`
- Motivo: Brecha de cobertura señalada por auditor.
- Antes: null
- Después: "agregado"

## Verificaciones
- D-TRI-014: art. 8 n) N°3, art. 11 e), art. 35 A leídos en fuentes/bcn_dl825_xml.
- D-TRI-016: art. 3° bis leído en fuentes/bcn_dl825_xml (la exclusión de publicidad/procesamiento de pagos se indicó según el auditor; texto no releído íntegro).
- D-TRI-007: FAQ SII fuentes/sii_faq_f29_plazos.html confirma días 12/20/28.
- D-TRI-015: CT art. 97 N°10 leído en fuentes/bcn_dl830_xml.
- D-TRI-021/022: fuentes/bcn_ley21850_xml (art. sexto transitorio) y fuentes/sii_circular53_2025.pdf.
