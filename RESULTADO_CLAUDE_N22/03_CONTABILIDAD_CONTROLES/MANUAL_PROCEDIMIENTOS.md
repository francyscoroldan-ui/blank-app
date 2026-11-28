# Manual de procedimientos contables y de control (Equipo B, Misión N22)

Fecha base: 2026-11-28. Moneda: CLP enteros. Estado: investigación y simulación sobre datos sintéticos. No hay empresa constituida, cuentas reales ni documentos tributarios emitidos. Nada de este manual es dictamen legal ni contable: debe revisarlo un contador habilitado chileno antes de operar.

Etiquetas usadas en todo el documento:
- **VERIFICADO (fuente)**: texto oficial leído el 2026-11-28 (URL en sección 1).
- **RECOMENDACIÓN**: criterio de control propuesto por este equipo.
- **SUPUESTO**: dato asumido para poder calcular; no es decisión aprobada.
- **PENDIENTE**: decisión del fundador.
- **NO VERIFICADO**: no se pudo comprobar en fuente oficial; queda como parámetro.

Redondeo: cada importe se redondea a peso entero, mitad hacia arriba, sobre fracción exacta (`generar_asientos.py`, función `rhu`). Neto = redondeo(bruto / 1,19); IVA = bruto − neto (así neto + IVA = bruto siempre). La prorrata de días se redondea por período y el último tramo toma el saldo (no quedan residuos).

## 1. Qué se verificó y qué no

| # | Hecho | Estado | Fuente y fecha de consulta |
|---|---|---|---|
| 1 | Tasa IVA 19% sobre base imponible | VERIFICADO | DL 825, art. 14. https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6369 (2026-11-28) |
| 2 | Devoluciones, descuentos y servicios resciliados rebajan el débito fiscal si ocurren dentro de 6 meses (nota de crédito) | VERIFICADO (texto leído; condiciones finas por revisar) | DL 825, art. 21 N°1-2, misma URL |
| 3 | Crédito fiscal = IVA recargado en facturas de adquisiciones/servicios destinados al giro | VERIFICADO | DL 825, art. 23 N°1, misma URL |
| 4 | Servicios: el IVA se devenga al emitir factura/boleta; si no se emitió ni correspondía emitir, al percibirse la remuneración | VERIFICADO | DL 825, art. 9 (devengo), texto leído en la misma URL |
| 5 | El IVA grava servicios prestados o utilizados en Chile; los prestados en forma remota se presumen utilizados en Chile según la norma | VERIFICADO el texto de art. 5; su aplicación a proveedores de nube del exterior: NO VERIFICADO | DL 825, art. 5, misma URL |
| 6 | Quien deba acreditar renta efectiva lo hace con contabilidad fidedigna; libros y documentación se conservan mientras esté pendiente el plazo de revisión del SII | VERIFICADO | Código Tributario, art. 17. https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6374 (2026-11-28) |
| 7 | Plazo de revisión del SII: 3 años desde el vencimiento del pago; 6 años si la declaración no se presentó o fue maliciosamente falsa | VERIFICADO | Código Tributario, art. 200, misma URL |
| 8 | Régimen Pro Pyme general (art. 14 D N°3): ingresos del giro percibidos y gastos pagados; depreciación instantánea e íntegra de activos físicos del inmovilizado; libro de ingresos y egresos si no está obligada a libro de compras y ventas; además libro de caja. Requisitos: capital efectivo inicial ≤ 85.000 UF y promedio de ingresos de 3 años ≤ 75.000 UF (tope absoluto 85.000 UF) | VERIFICADO (texto leído) | LIR (DL 824), art. 14 letra D. https://www.bcn.cl/leychile/consulta/obtxml?opt=7&idNorma=6368 (2026-11-28) |
| 9 | Pro Pyme transparente (art. 14 D N°8): opcional si los propietarios son contribuyentes de impuestos finales | VERIFICADO (solo el enunciado) | LIR, art. 14 D N°8, misma URL |
| 10 | Depreciación normal sobre vida útil fijada por el SII; acelerada = un tercio de esa vida (no si la vida es < 3 años) | VERIFICADO el principio; la **tabla de vida útil (años del computador, etc.) NO VERIFICADO** | LIR, art. 31 N°5. El sitio del SII (www.sii.cl) devolvió página de error 404 en las pruebas del 2026-11-28; no se pudo leer la resolución con la tabla |
| 11 | Gastos de organización y puesta en marcha: amortizables hasta en 6 ejercicios consecutivos | VERIFICADO el texto; su aplicación a gastos previos del fundador: NO VERIFICADO | LIR, art. 31 N°9, misma URL |
| 12 | Si el contribuyente será afecto a IVA, si emite boleta o factura electrónica, y plazo del F29 | NO VERIFICADO (depende del giro y régimen no definidos) | — |
| 13 | Retención de boletas de honorarios (Ley 21.133): 10,75% en 2020 subiendo hasta 15,25% en 2026, 16% en 2027 y 17% en 2028; la tasa aplicable es la del año de la boleta | VERIFICADO | SII, https://www.sii.cl/destacados/boletas_honorarios/aumento_gradual.html y noticia del 26-12-2025 https://www.sii.cl/noticias/2025/261225noti01smn.htm (consulta 2026-11-28; copias en `fuentes/sii_aumento_gradual.html` y `fuentes/sii_noticia_15_25.htm`). Que GENIO, siendo Pro Pyme sin contabilidad completa, sea **agente retenedor** (LIR art. 74 N°2): NO VERIFICADO (no se pudo leer el texto del artículo) |
| 14 | Comisiones reales de pasarela, de tienda móvil y cargos por disputa | NO VERIFICADO; hipotéticas 3,5% neto + IVA y CLP 5.000 | — |
| 15 | Tipo de cambio | Los 950 y 962 CLP/USD son HIPOTÉTICOS. Fuente que corresponde usar: dólar observado del Banco Central (NO consultado) | — |
| 16 | Régimen tributario aplicable al fundador y si puede operar sin constituir empresa | PENDIENTE (verificación profesional) | — |

## 2. Cinco magnitudes que no deben confundirse

Con los datos sintéticos de `ESTADOS.md` al 2027-01-31:

| Magnitud | Qué mide | Valor al 2027-01-31 | Dónde se ve |
|---|---|---:|---|
| Resultado contable | Ingresos devengados menos gastos devengados | 204.920 | Estado de resultados |
| Base tributaria | Lo que ordena la ley del régimen elegido (Pro Pyme general: percibido/pagado, depreciación instantánea) | ver ilustración 2026 en `ESTADOS.md` (−116.581, no apta para declarar) | Cálculo aparte del contador |
| Flujo de caja | Entradas y salidas de dinero en el período (incluye aportes, préstamo, retiros, IVA) | variación de 216.126 en enero | Flujo mensual |
| Dinero de terceros | Fondos que GENIO custodia y debe a vendedores (PulgaMercado futuro) | 0 (escenario base); 19.000 en la vista futura | Cuentas 1109 / 2108 |
| Caja disponible | Banco de la empresa menos obligaciones exigibles a corto plazo | 319.819 | Magnitudes en `ESTADOS.md` |

Reglas:
1. Cobrar no es ganar. Un pago por adelantado crea **ingreso diferido** (pasivo, cuenta 2104) y se reconoce como ingreso día a día. Ejemplo: el cliente A paga 3.000 el 10-dic; el 31-dic solo 1.789 (22/31 de 2.521) son ingreso.
2. IVA cobrado no es ingreso: va a 2102 y se paga al fisco (por F29), por eso se descuenta de la caja disponible vía 2109.
3. Un activo no es un gasto: el computador (neto 100.000) se activa en 1201 y se deprecia contablemente; en la ilustración Pro Pyme la depreciación instantánea lo deduce completo el mismo año. La diferencia entre ambos tratamientos se documenta, no se "arregla" en los libros.
4. Un pago a un afiliado, un reembolso o un contracargo no se compensan contra ingresos sin dejar rastro: cada uno tiene su asiento y su referencia.
5. El préstamo y el aporte del dueño son caja pero no ingreso; el retiro es caja que sale pero no gasto.
6. El dinero de terceros nunca se suma al ingreso ni a la caja disponible, aunque pase por una cuenta de GENIO.

## 3. Plan de cuentas mínimo

Archivo: `PLAN_CUENTAS.csv` (41 cuentas: codigo,nombre,tipo,naturaleza,uso). Estructura: 1xxx activo, 2xxx pasivo, 3xxx patrimonio, 4xxx ingresos, 5xxx costos directos, 6xxx gastos. Reglas de uso:
- Una cuenta bancaria (1102) solo para la empresa; los fondos de terceros, si existen, van en cuenta aparte (1109) y su contrapartida es 2108.
- 4103 (contra-ingreso) se usa solo cuando el ingreso ya fue devengado; si el servicio aún no se presta, el reembolso rebaja 2104.
- 3102 recibe todo gasto personal pagado desde la empresa.
- No se crean cuentas nuevas sin dejar nota con fecha y motivo en el registro de cambios del plan.

## 4. Políticas de reconocimiento

### 4.1 Ingresos
**Suscripción mensual GENIO.OS pagada al inicio** (casos C04, C06 a C10): al confirmarse el pago se acredita 2104 por el neto y 2102 por el IVA (supuesto: precio 3.000 con IVA incluido; PENDIENTE decidir si el precio es con o sin IVA). Cada día se devenga neto/días del período; el cierre mensual traspasa a 4101. El período es de fecha a fecha (10-dic a 09-ene = 31 días). Referencia: DL 825 art. 9 sobre devengo del IVA; el criterio de ingreso contable es RECOMENDACIÓN de devengo del servicio.

**Licencia única GENIO Personal** (casos C12, C13): el ingreso se reconoce completo a la entrega de la licencia (4102). SUPUESTO: no incluye servicio conectado, actualizaciones obligatorias ni soporte comprometido. Si el fundador promete actualizaciones por tiempo definido, parte del precio pasa a diferido (PENDIENTE; revisar con contador).

**Acceso gratuito o de prueba (influencers, 2 días por semana)**: no genera ingreso ni asiento. El costo en nube de esos usuarios se contabiliza igual en 5101; se mide aparte con un indicador de costo por usuario de prueba (control, no cuenta).

**Cobro pendiente o rechazado** (C05): RECOMENDACIÓN principal: no dar acceso ni emitir documento hasta el pago confirmado; así no hay asiento. Si se otorga gracia, se registra cuenta por cobrar contra diferido e IVA (solo si se emitió documento, art. 9) y, si vence sin pago, se **reversa** exactamente (asientos 10 y 11 de `ASIENTOS.csv`): la venta nunca existió. Un intento rechazado sin acceso no se contabiliza; queda en el registro de eventos con su referencia.

**Cancelación** (C06): si no hay reembolso, el servicio sigue hasta el fin del período y el diferido se devenga normal. Si la política (PENDIENTE) concede reembolso de días no usados: bruto = 3.000 × días no usados / días del período (21/31 = 2.032); el neto 1.708 e IVA 324 se rebajan (nota de crédito, art. 21), 813 queda como ingreso por los 10 días usados.

**Devolución total** (C07): si ocurre en el período, se anulan diferido e IVA y se devuelve el bruto. La comisión de la pasarela no se recupera (SUPUESTO; verificar contrato) y queda como gasto 5102; la comisión de afiliado no pagada se reversa.

**Devolución parcial** (C08): rebaja de precio contra el diferido (neto 840, IVA 160 por CLP 1.000). El devengo posterior se calcula sobre el neto rebajado (1.681).

**Contracargo** (C09, C10): al notificarse, el monto retenido por la pasarela sale de 1103 hacia 1107 (activo en disputa); el cargo de la disputa va a 5104 con su IVA. Si se pierde: contra-ingreso 4103 (2.521) y rebaja del IVA (479) — el ajuste de IVA por contracargo perdido es **NO VERIFICADO**; consultar contador antes de aplicarlo. Si se gana: la pasarela libera y 1107 vuelve a 1103 (C10). El servicio sigue prestado durante la disputa; la política de bloqueo es PENDIENTE.

**Descuentos, pausas y reactivaciones**: un descuento se refleja como menor precio (neto e IVA recalculados sobre el precio descontado). Una pausa congela el devengo (los días no prestados se mantienen en 2104 y se prorrogan el período, o se reembolsan según política PENDIENTE). Una reactivación crea un nuevo período con nueva referencia; no se sobrescribe el anterior.

### 4.2 Comisiones de pasarela
Se descuentan en la liquidación (neto = bruto − comisión − IVA de la comisión). Se contabilizan **al registrar el cobro** (5102 + IVA crédito 1105 por 20) aunque el banco reciba el neto después. Por eso 1103 representa dinero de la empresa en poder de la pasarela. Si la pasarela no emite factura afecta a nombre de la empresa, el IVA de la comisión no es crédito y pasa a 6107 (NO VERIFICADO; depende de cómo facture la pasarela).

### 4.3 Comisiones de afiliados (C11)
- Se **devengan** (5103 contra 2103) cuando el pago del cliente queda confirmado, porque desde ese momento nace la obligación condicionada al contrato de afiliación.
- Se **pagan** después de una ventana de reembolso (HIPOTÉTICA 14 días; PENDIENTE). Pago el 2027-01-15 por 4.000 brutos con boleta 2027: retención 16% = 640 (a 2110), líquido 3.360 (VERIFICADO tasa SII; ver fila 13). Con boleta de 2026 sería 15,25% = 610 (líquido 3.390); la tasa depende del año de emisión de la boleta (`RET_HONORARIOS` y `BOLETA_ANIO` en `generar_asientos.py`). Falta confirmar si GENIO debe retener (NO VERIFICADO, LIR art. 74 N°2) y qué documento entrega el afiliado (boleta de honorarios, factura o ninguno si no es residente).
- Se **revierten**: antes del pago (C07, la comisión de C se reversa contra 5103) y después del pago (C09, E: se crea cuenta por cobrar 1108 por 1.000 que se compensa contra comisiones futuras, sin tocar el ingreso).
- Cómputo de "meses pagados" (propuesta, no cambia comisiones ni precio): un mes cuenta solo si el pago está liquidado por la pasarela, no reembolsado ni disputado perdido; el mes reembolsado o contracargado deja de contar y la comisión se revierte; los meses pagados por pausas o por descuentos cuentan igual si hubo pago; si el cliente tiene dos enlaces, se paga solo al **último clic atribuido dentro de la ventana** definida (PENDIENTE); dos productos (suscripción y licencia) generan una comisión cada uno por separado. Esta regla es una propuesta para decisión del fundador.
- Una venta sin enlace de afiliado, un registro gratuito o una cuenta sin pago no generan asiento de comisión. No existe cadena de niveles.
- La división deseada 1.000 fundador / 1.000 vendedor / 1.000 operación sobre el precio de 3.000 no es un asiento: el fundador solo puede retirar utilidad real, no "su tercio" automático. Con IVA incluido, 3.000 bruto = 2.521 neto + 479 IVA; menos comisión neta de pasarela 105 (el IVA de 20 es crédito) y afiliado 1.000, quedan 1.416 antes de nube y soporte (cascada completa en 4.10). Si el fundador toma 1.000, quedan 416 antes de nube y soporte, por debajo de los 1.000 deseados (con comisión de afiliado 500 a partir del mes 4 quedan 916). Es hallazgo para el fundador, sujeto a los supuestos de IVA incluido y comisión hipotética.

### 4.4 Gastos
- **Nube y API en USD** (C14, C14B): el servicio de software, almacenamiento, plataformas o infraestructura informática prestado por un extranjero es hecho gravado (DL 825 art. 8 letra n) N°3, VERIFICADO en BCN 2026-11-28). Se registra el gasto en la fecha de la factura del proveedor al tipo de cambio de ese día (hipotético 950) y se paga a otro (962); la diferencia (149) va a 6106 o 4201. Dos variantes según la situación de GENIO:
  - **Variante A (en BASE, C14): GENIO es contribuyente de IVA.** Es sujeto del impuesto como beneficiario del servicio (art. 11 letra e), VERIFICADO), emite Factura de Compra y registra débito (2102: 2.238) y crédito (1105: 2.238) por la misma cifra; efecto neto en IVA 0 **si tiene derecho a crédito** (art. 23, VERIFICADO el texto). Al proveedor solo se le paga el monto base: 11.780 más diferencia de cambio 149. Si el crédito no procediera (por ejemplo, gasto no vinculado al giro), los 2.238 pasan a 6107 y el costo sube.
  - **Variante B (ALT, C14B, escenario `ALT_NUBE_SIN_CREDITO`): antes del inicio de actividades o sin ser contribuyente.** El proveedor extranjero recarga el IVA (régimen simplificado de no domiciliados, art. 35 A, VERIFICADO el enunciado) y es costo sin crédito: costo total 14.018 (11.780 + 2.238 en 6107), pago 14.195 y diferencia de cambio 177. Costo adicional frente a A: 2.238 + 28.
  - Lo que no se verificó: si cada proveedor concreto está registrado en el régimen simplificado y recarga IVA en su factura (depende de cada proveedor; NO VERIFICADO), y la forma exacta y plazo de la Factura de Compra (NO VERIFICADO).
- **Dominio anual** (C15): se paga 12 meses por adelantado; se activa neto 10.084 en 1106 (gasto pagado por anticipado) y se amortiza 840 por mes (el último mes toma el saldo).
- **Costos de operación** (C17): factura nacional a crédito: 6104 neto, IVA crédito 1105, pasivo 2101.
- **Honorarios**: la boleta de honorarios lleva retención con la tasa del año de la boleta (15,25% en 2026, 16% en 2027, 17% en 2028; VERIFICADO SII, fila 13 de la sección 1); se registra en 2110. Si GENIO está obligado a retener: NO VERIFICADO (LIR art. 74 N°2).
- **Gastos previos a la formalización** (C03): los gastos anteriores al inicio de actividades pagados por el dueño se registran en 6105 contra 2106 con respaldo, y se reembolsan o se capitalizan como aporte según se decida. Tratamiento tributario (LIR art. 31 N°9) y posibilidad de IVA crédito: NO VERIFICADO.
- Un gasto sin documento de respaldo no se registra como gasto sino como retiro del dueño hasta que se regularice.

### 4.5 Activo vs gasto y depreciación (C16)
- **Umbral de activación** (RECOMENDACIÓN, PENDIENTE de fijar con contador): sobre CLP 100.000 neto con vida superior a un año se activa; bajo ese monto, gasto del mes.
- Depreciación contable lineal mensual desde el mes siguiente a la compra: neto 100.000 / 72 meses = 1.389 (la vida útil de 72 meses es HIPOTÉTICA; tabla SII NO VERIFICADA).
- Tributariamente en Pro Pyme general la depreciación es instantánea e íntegra (VERIFICADO art. 14 D N°3 letra d). La diferencia contable–tributaria se muestra en `ESTADOS.md` y se concilia cada cierre anual.
- Un equipo de uso mixto personal/empresa no se activa entero; solo la proporción afecta al negocio (PENDIENTE de política).

### 4.6 Aportes, préstamos y retiros del dueño (C01, C02, C03, C18)
| Operación | Asiento | Regla |
|---|---|---|
| Aporte de capital | Dr 1102 / Cr 3101 | No es ingreso; sin pacto de devolución |
| Préstamo del dueño | Dr 1102 / Cr 2107 | Con contrato escrito y calendario; se devuelve por 2107, no por 3102 |
| Gasto pagado por el dueño | Dr gasto / Cr 2106 | Con documento a nombre de la empresa si es posible; se reembolsa o se recapitaliza |
| Retiro | Dr 3102 / Cr 1102 | No es sueldo ni gasto; solo con utilidad y caja disponible (RECOMENDACIÓN) |
| Gasto personal pagado con la cuenta de la empresa | Dr 3102 / Cr 1102 | Nunca a gastos de operación; si ya se registró mal, se **reversa** y se vuelve a registrar (C18, asientos del 22 y 25 de enero) |

Separación personal/empresa (RECOMENDACIÓN): una cuenta bancaria y una tarjeta solo de la empresa; ningún cobro de clientes cae en una cuenta personal; cada retiro con fecha, monto y motivo; reembolso mensual de los gastos personales pagados por error. Mezclar fondos debilita la prueba de que un gasto pertenece al negocio.

### 4.7 Ventas a crédito (C13)
Venta de 100 licencias a una empresa revendedora con factura y pago a 30 días: Dr 1104 300.000 / Cr 4102 252.101 y 2102 47.899. El ingreso se reconoce a la entrega aunque no se haya cobrado (devengo). Al cobro: Dr banco / Cr 1104. Controles: antigüedad de saldos mensual; sobre 60 días (PARÁMETRO) se revisa la incobrabilidad y se decide una provisión con el contador. Para B2C no se recomienda venta a crédito.

### 4.8 Dinero de terceros, PulgaMercado futuro (C22; escenario FUTURO)
Escenario base asumido (a validar con abogado/contador): GENIO **no cobra ni liquida** las ventas de terceros. Entonces no hay asientos de PulgaMercado y el bruto de los vendedores no aparece en GENIO.

Si en el futuro GENIO recauda por cuenta del vendedor:
- Cuenta bancaria segregada (1109) y pasivo 2108. Compra de 10.000: Dr 1109 / Cr 2108.
- Solo la tarifa (hipotética 5% = 500: neto 420 + IVA 80) es ingreso (4104); el resto se paga al vendedor (9.500).
- Se traspasa la tarifa a la cuenta operativa solo cuando está devengada; el saldo de 1109 siempre debe igualar 2108 (el script lo comprueba: a 2027-02-28 son 19.000 y 19.000).
- Si GENIO actúa como comisionista y emite documento solo por su tarifa, o como vendedor de lo ajeno con documento por el total, cambia el IVA y la base: **NO VERIFICADO**, consultar contador y abogado. Posibles efectos regulatorios de custodiar dinero ajeno (p. ej. normas de medios de pago): NO VERIFICADO.

### 4.9 Moneda extranjera
Se registra a la fecha del documento; al pagar se reconoce la diferencia (4201/6106). A fin de año se reexpresan las partidas monetarias pendientes en USD (cuentas por pagar) al dólar observado de cierre (RECOMENDACIÓN; método tributario NO VERIFICADO).

### 4.10 Cascada única de reparto por unidad

Calculada por `cascada_unitaria.py` (salida en `cascada_unitaria_salida.txt`). Precio 3.000 con IVA incluido (SUPUESTO). La comisión de pasarela hipotética de 3,5% se aplica sobre el **bruto de 3.000 y es neta de IVA**: 105 más IVA 20 que es crédito fiscal (en total 125, 4,17% del bruto). Nube (460) y soporte (120) son cifras del economista y no están verificadas; se tratan como netas de IVA.

| Paso | Base | IVA de pasarela no recuperable | Nube con IVA sin crédito |
|---|---:|---:|---:|
| Precio bruto | 3.000 | 3.000 | 3.000 |
| − IVA débito | −479 | −479 | −479 |
| = Neto | 2.521 | 2.521 | 2.521 |
| − Pasarela | −105 | −125 | −105 |
| − Comisión afiliado (meses 1 a 3) | −1.000 | −1.000 | −1.000 |
| − Nube/API | −460 | −460 | −547 |
| − Soporte | −120 | −120 | −120 |
| **= Resultado antes del fundador** | **836** | 816 | 749 |
| − Fundador | −1.000 | −1.000 | −1.000 |
| **= Operación tras fundador** | **−164** | −184 | −251 |

Conciliación con la cifra del economista: 836 es el resultado después de pasarela, afiliado, nube y soporte y antes de pagar al fundador; equivale a 416 (la cifra anterior de este manual, que ya descontaba al fundador) − 460 + 1.000 − 120. Al descontar al fundador queda 416 − 460 − 120 = **−164** por unidad. La cifra 416 de la sección 4.3 y el 836 son la misma cascada en distinto orden. No tuve acceso a la planilla del economista: la equivalencia se calculó solo con los números entregados por el director.
Sensibilidades: si el IVA de la pasarela no se recupera, −20 (−184). Si la nube lleva IVA sin crédito: −87 con nube de 460 neto (−251); la cifra de −76 del director corresponde a una nube de 400 neto (400 × 19% = 76) y debe cotejarse con el economista. Con comisión de afiliado de 500 desde el mes 4, la operación tras fundador pasa de −164 a +336 por unidad. Esta tabla es un cálculo con supuestos, no un compromiso de resultado.


## 5. Índice de casos de ASIENTOS.csv

`ASIENTOS.csv` (columnas: caso, asiento, fecha, cuenta, debe, haber, glosa, escenario, ref) fue generado por `generar_asientos.py` y verificado por `verificar_asientos.py` (73 asientos, 194 líneas, todos cuadran).

| Caso | Contenido |
|---|---|
| C01 | Aporte de capital |
| C02 | Préstamo del dueño |
| C03 | Gastos previos a la formalización y reembolso al dueño |
| C04 | Suscripción pagada al inicio, devengo, renovación |
| C05 | Cobro pendiente (gracia) y rechazado, con reversa |
| C06 | Cancelación con reembolso prorrateado |
| C07 | Devolución total y reversa de comisión de afiliado |
| C08 | Devolución parcial |
| C09 | Contracargo perdido, cargo de disputa, clawback de comisión |
| C10 | Contracargo ganado |
| C11 | Comisión de afiliado devengada, pagada y revertida |
| C12 | Venta de licencia única |
| C13 | Venta a crédito (factura, cobro a 30 días) |
| C14 / C14B | Nube/API en USD con diferencia de cambio; variante A (contribuyente, Factura de Compra) y ALT B (IVA recargado sin crédito) |
| C15 | Dominio anual y amortización |
| C16 | Equipo computacional y depreciación |
| C17 | Costos de operación a crédito |
| C18 | Retiro, gasto personal, corrección por reversa |
| C19 | Liquidaciones de pasarela al banco |
| C20 | Determinación y pago de IVA |
| C22 | PulgaMercado futuro (escenario FUTURO) |

Para reproducir: `python3 -I generar_asientos.py && python3 -I verificar_asientos.py && python3 -I conciliar.py`.

## 6. Cambios de procedimiento según régimen

No se determinó el régimen aplicable (PENDIENTE: verificación profesional). Matriz de impacto:

| Tema | Contabilidad completa (renta efectiva por devengo) | Pro Pyme general (art. 14 D N°3) | Pro Pyme transparente (art. 14 D N°8) | Presunta / honorarios / sin giro |
|---|---|---|---|---|
| Qué es exigible | Libros de contabilidad fidedigna (CT art. 17) | Libro de ingresos y egresos y libro de caja si no está obligada a llevar compras y ventas (VERIFICADO); condiciones por UF (VERIFICADO) | Requiere opción y que los propietarios sean contribuyentes de impuestos finales (VERIFICADO el enunciado); detalle de registros NO VERIFICADO | NO VERIFICADO si aplican; no cambia IVA ni documentos |
| Reconocimiento de ingresos | Devengado | Contable sigue devengado; base tributaria usa ingresos **percibidos** (VERIFICADO) | Igual que Pro Pyme general en base; imputación al dueño NO VERIFICADA | NO VERIFICADO |
| Gastos | Devengados y necesarios | Pagados (VERIFICADO); deben seguir siendo necesarios para producir renta | Igual | NO VERIFICADO |
| Activos | Depreciación según vida útil SII | Depreciación instantánea (VERIFICADO) | Igual | NO VERIFICADO |
| Qué cambia en este manual | Nada: el libro del manual ya es devengado | Se mantiene el libro devengado y se agrega **cada cierre** la conciliación a base percibido/pagado (tabla de `ESTADOS.md`); el diferido y las cuentas por cobrar son partidas de conciliación | Igual; más control del retiro del dueño porque tributa en su cuenta (NO VERIFICADO) | Sin libro obligatorio no elimina la necesidad de registros para IVA y respaldos |
| Cobro vs ingreso | El diferido no es ingreso hasta devengarse | El diferido cobrado suma a la base del año de cobro | Igual | — |

Impactos que no dependen del régimen: el IVA se determina por mes si hay hecho gravado (DL 825); documentos, conservación (CT art. 17 y 200) y conciliaciones no cambian.

**Escenario "sin inicio de actividades ⇒ IVA 0": NO VÁLIDO legalmente.** No tener inicio de actividades no elimina el hecho gravado del DL 825 ni la obligación de presentar la declaración de inicio dentro de los dos meses siguientes a comenzar el negocio (Código Tributario art. 68, VERIFICADO el texto leído en BCN 2026-11-28; las excepciones por resolución del Director: NO VERIFICADO). Por tanto no se usa `IVA = 0` como escenario operativo. Si se vendiera antes de iniciar actividades, es un **escenario de riesgo y regularización**: el IVA igual se debe, no hay crédito por compras anteriores (NO VERIFICADO tratamiento exacto), puede haber multas e intereses (NO VERIFICADO monto) y el contador debe regularizar antes de seguir cobrando. Procedimiento recomendado: no cobrar hasta iniciar actividades; si ya se cobró, registrar el IVA como pasivo (2102) igual que en el escenario base y consultar al contador.

## 7. Parámetros pendientes de decisión o verificación

Precio con o sin IVA incluido; régimen y afectación a IVA; ventana de reembolso y pago de afiliados; política de reembolso por cancelación; umbral de activación; tratamiento de gastos previos; si GENIO debe retener (LIR art. 74 N°2) y forma de documentar al afiliado; comisión real de pasarela y de canal móvil; tipo de cambio y documento de respaldo; vida útil SII; cierre de contracargos y ajuste de IVA; método de PulgaMercado; plazo y forma de conservación electrónica.
