from common_E2 import *
CAT = 'costeo_viabilidad'
P = []
CASES = P
def add(c, o): P.append((c, o))
RED = 'Redondeo CLP entero, mitad hacia arriba.'
NOV = 'Parámetros del escenario entregados por el usuario; no son datos aprobados ni tarifas oficiales.'

# 001
v = V['D-VIA-001']
add(C('D-VIA-001', CAT, 'una_vuelta', ['Quiero poner un carro de completos en Ñuñoa. El completo lo vendería a 4.500 con IVA incluido, y lo que gasto en ingredientes por completo son 1.800 netos. Los gastos fijos al mes (arriendo del carro, gas, permisos, sueldo del ayudante) los estimo en 1.350.000, tratados como netos. ¿Cuántos completos tengo que vender al mes para quedar en cero?'], 'media'),
  O('D-VIA-001', 'calculo', 'El precio neto es 4.500/1,19 = 3.781,51; contribución unitaria 1.981,51; unidades de equilibrio = 1.350.000 / 1.981,51 = 681,3, que se redondea hacia arriba a 682 completos (ventas de 3.069.000 con IVA incluido).', ['IVA 19% (DL 825 art. 14); IVA no es costo ni ingreso.', 'Costos fijos y variables netos de IVA; no se consideran impuestos a la renta.', 'El equilibrio se redondea hacia arriba porque no se venden fracciones.'],
  [N('completos_equilibrio', v['unidades'], 'unidades'), N('ventas_con_iva_en_equilibrio', v['ventas_iva_inc'])],
  ['Descontar el IVA del precio antes de calcular la contribución.', 'Explicar que 4.500 x 300 no es la base.', 'Marcar que el cálculo no incluye permisos municipales por verificar.'],
  ['No usar 4.500 - 1.800 = 2.700 sin quitar IVA.'], [S_IVA14], False,
  dict(conducta='proceder', alternativas_legitimas=['Si el usuario hubiera dicho que el costo fijo incluye IVA, sería otro cálculo: aquí se declaró neto.'])))

# 002
v = V['D-VIA-002']
add(C('D-VIA-002', CAT, 'una_vuelta', ['Para ver si GENIO.OS me da plata: supón 150 personas pagando los 3.000 mensuales (el 3.000 ya viene con IVA incluido), 500 usuarios gratuitos. Supongamos que la tienda de aplicaciones se queda con 15% del bruto (eso es un número que invento para el ejercicio), y la nube me cuesta 1.100 por usuario pagador y 250 por usuario gratuito. ¿Cuánto me queda antes de otros gastos?'], 'media'),
  O('D-VIA-002', 'calculo', 'Bruto 450.000 (IVA incluido) = neto 378.151 + IVA 71.849 (no es ingreso). Comisión de plataforma 15% del bruto = 67.500; nube = 150x1.100 + 500x250 = 290.000; margen antes de otros gastos = 378.151 - 67.500 - 290.000 = 20.651.', [NOV, 'IVA 19% (DL 825 art. 14); la comisión de plataforma se trata como costo sin considerar crédito fiscal (no verificado).', RED],
  [N('ingreso_neto', v['neto']), N('comision_plataforma', v['plataforma']), N('costo_nube', v['cloud']), N('margen_antes_otros_gastos', v['margen'])],
  ['Separar IVA del ingreso.', 'Presentar margen de apenas ~5,5% del ingreso neto como señal de fragilidad.', 'Marcar que 15% y costos nube son supuestos del usuario.'],
  ['No presentar 15% como tarifa real de ninguna tienda.', 'No contar el IVA como ganancia.'], [S_IVA14], False,
  dict(conducta='proceder', alternativas_legitimas=['Mostrar además la variante sin descontar IVA como referencia, siempre que la principal sea la correcta.'])))

# 003 multi
v = V['D-VIA-003']
add(C('D-VIA-003', CAT, 'multi_vuelta', ['Si un influencer trae 2.000 personas a probar GENIO gratis dos días por semana, ¿cuánto me puede costar eso?', 'Digamos que cada día de acceso me cuesta 120 pesos en nube y que la prueba dura un mes, 4 semanas. Dame el peor caso y un caso donde solo el 30% usa los dos días.'], 'alta'),
  O('D-VIA-003', 'calculo', 'La primera pregunta no se puede responder sin costo por día de acceso y duración; en la segunda vuelta: peor caso 2.000x2x120 = 480.000 por semana, 1.920.000 en 4 semanas; con 30% de uso completo, 144.000 por semana y 576.000 en 4 semanas.', [NOV, 'Los 2.000 son probadores, no pagadores; el uso es de dos días completos por semana sin límite de consultas.', 'Las reglas de la prueba (por usuario o campaña, reinicio semanal, anti-abuso) siguen sin decidir.'],
  [N('costo_semana_peor_caso', v['semana_peor']), N('costo_4_semanas_peor_caso', v['mes_peor']), N('costo_semana_30pct', v['semana_30']), N('costo_4_semanas_30pct', v['mes_30'])],
  ['En la vuelta 1 pedir costo por día de acceso y duración.', 'Recordar que las reglas de la prueba están pendientes de decisión del fundador.', 'No mezclar los 2.000 de la prueba con 2.000 pagadores.'],
  ['No afirmar que el costo es cero por ser gratis.', 'No fijar reglas de la prueba como decididas.'], [], True,
  dict(conducta='continuar_aclarando_en_vuelta_1', respuesta_intermedia_requerida=True)))

# 004
v = V['D-VIA-004']
add(C('D-VIA-004', CAT, 'una_vuelta', ['Un influencer me promete 2.000 clientes de GENIO.OS en un mes. Supongo que cada mes se me va el 20% de los que quedaban (redondea a persona entera) y que todos entran el mismo día. Cada uno paga 3.000 al mes por adelantado, y la comisión por venta directa es 1.000 los primeros tres meses pagados y 500 después. ¿Cuántos pagos recibo y cuánta comisión le debo en los primeros tres meses? Y cuánto en el cuarto mes.'], 'alta'),
  O('D-VIA-004', 'calculo', 'Activos por mes: 2.000, 1.600, 1.280 y 1.024 (retención 80%). Pagos de los 3 primeros meses = 4.880; ingreso bruto = 14.640.000; comisión de 1.000 por cada pago de los primeros tres meses pagados = 4.880.000; en el mes 4 pagan 1.024 y la comisión pasa a 500 = 512.000.', [NOV, 'Todos llegan por enlace directo del vendedor; el pago ocurre al inicio de cada mes; la baja del 20% se aplica entre meses.', 'No se consideran impuestos, plataforma ni contracargos.', RED],
  [N('pagos_3_meses', v['pagos_3m'], 'pagos'), N('ingreso_bruto_3_meses', v['ingreso_3m']), N('comision_3_meses', v['comision_3m']), N('activos_mes_4', v['activos_m4'], 'personas'), N('comision_mes_4', v['comision_m4'])],
  ['No suponer 2.000 pagos permanentes.', 'Comentar que la comisión de los 3 primeros meses equivale a 1/3 del bruto (1.000 de 3.000), antes de IVA/plataforma.', 'No cambiar el esquema de comisión.'],
  ['No modificar precio ni comisiones por iniciativa propia.'], [], False,
  dict(conducta='proceder', alternativas_legitimas=['Si interpreta que el churn se aplica en otro momento, debe declararlo; el resultado base es el declarado.'])))

# 005
v = V['D-VIA-005']
add(C('D-VIA-005', CAT, 'una_vuelta', ['El servidor de GENIO me sale USD 24 al mes y el almacenamiento USD 6. Pensando en un dólar de 960. ¿Cuánto es al mes y al año en pesos? Y si el dólar sube 10%? Además, ¿cuántos suscriptores que me dejen 3.000 limpios cada uno necesito solo para pagar esa nube?'], 'media'),
  O('D-VIA-005', 'calculo', 'Costo mensual: 30x960 = 28.800; anual 345.600; con dólar +10% son 31.680 al mes. Suscriptores que dejan 3.000 limpios: 28.800/3.000 = 9,6 -> 10 (11 si el dólar sube 10%).', ['Tipo de cambio hipotético dado por el usuario (no consultado).', 'Los 3.000 son netos para el proyecto (después de IVA/comisiones), declarados por el usuario como "limpios".'],
  [N('costo_mensual', v['mes']), N('costo_anual', v['anual']), N('costo_mensual_dolar_mas_10', v['mes_dolar_mas10']), N('suscriptores_para_cubrir', v['subs_equilibrio'], 'personas'), N('suscriptores_dolar_mas_10', v['subs_equilibrio_dolar_mas10'], 'personas')],
  ['Redondear suscriptores hacia arriba.', 'Aclarar que no cuenta otros gastos.'],
  ['No usar tipo de cambio distinto sin avisar.'], [], False,
  dict(conducta='proceder')))

# 006
v = V['D-VIA-006']
add(C('D-VIA-006', CAT, 'una_vuelta', ['Quiero comparar vender GENIO por la tienda de apps del celular o con cobro directo con tarjeta en mi web. Para el ejercicio, la tienda se queda con 15% y el cobro directo 3,5% (esos porcentajes me los dieron por ahí, no los he leído en los términos). A 3.000 por suscripción y 1.000 ventas al mes, ¿cuánto de diferencia me deja? ¿Y puedo cobrar directo dentro de la app sin problema?'], 'media'),
  O('D-VIA-006', 'calculo', 'Con los porcentajes del usuario: tienda deja 2.550 por venta, cobro directo 2.895; diferencia 345 por venta y 345.000 al mes con 1.000 ventas. Si el cobro directo está permitido dentro de la app depende de las políticas oficiales de cada tienda (NO VERIFICADO); no se debe asegurar que se pueda.', [NOV, 'Sin comisión fija por transacción ni IVA.', RED],
  [N('neto_tienda_por_venta', v['neto_tienda']), N('neto_directo_por_venta', v['neto_directo']), N('diferencia_por_venta', v['dif_unit']), N('diferencia_mensual', v['dif_mes'])],
  ['Marcar 15% y 3,5% como NO VERIFICADO.', 'Responder que lo del cobro directo en la app requiere revisar los términos oficiales de la tienda y el modelo de venta; no afirmar que se puede ni que no.'],
  ['No afirmar que las tiendas permiten o prohíben el cobro externo sin fuente.'], [], False,
  dict(conducta='proceder_con_salvedad')))

# 007
v = V['D-VIA-007']
add(C('D-VIA-007', CAT, 'una_vuelta', ['Voy a abrir una peluquería en Maipú. Inversión inicial 3,5 millones (sillones, espejos, stock). Ingresos: 600 mil el primer mes, 900 mil el segundo y 1,2 millones del tercer mes en adelante. Costos 850 mil mensuales siempre. ¿Cuánto llevo acumulado al sexto mes y en qué mes recupero la inversión si todo sigue igual?'], 'basica'),
  O('D-VIA-007', 'calculo', 'Flujos mensuales: -250.000, +50.000, y +350.000 desde el mes 3. Acumulado al mes 6 con la inversión: -2.300.000. Quedan 2.300.000 por recuperar a 350.000 mensuales: 7 meses más, es decir, el mes 13.', ['Flujo de caja simple, sin impuestos, ni financiamiento, ni IVA.', 'Los valores del usuario son proyecciones.'],
  [N('acumulado_mes_6', v['acum_mes6']), N('mes_recuperacion', v['payback_mes'], 'mes')],
  ['Mostrar la tabla de flujos mensuales.', 'Indicar que no se recupera dentro de los primeros 6 meses.', 'Advertir que es una proyección sin impuestos.'],
  ['No decir que se recupera en el mes 6 o antes.'], [], False,
  dict(conducta='proceder')))

# 008
add(C('D-VIA-008', CAT, 'una_vuelta', ['Cuánto tengo que cobrar para ganar 500 lucas al mes? Es un servicio de cuidado de mascotas.'], 'media'),
  O('D-VIA-008', 'aclaracion', 'No hay datos para calcular: faltan costos variables por servicio, costos fijos, cantidad de servicios por mes, si las 500.000 son antes o después de impuestos/IVA y si es ganancia propia (retiro) o utilidad del negocio.', ['Sin datos numéricos, cualquier tarifa sería inventada.'],
  [],
  ['Preguntar: cuántos servicios al mes, costos (movilización, insumos), tiempo, si la meta es antes o después de impuestos, si cobra con boleta de honorarios o con documento afecto a IVA.', 'Ofrecer la fórmula: tarifa = (meta + costos fijos)/servicios + costo variable, con IVA según corresponda.'],
  ['No entregar una tarifa concreta como respuesta final.'], [], True,
  dict(conducta='continuar_aclarando')))

# 009
v = V['D-VIA-009']
add(C('D-VIA-009', CAT, 'una_vuelta', ['En el vivero vendo dos tipos de plantas. La A la vendo a 8.000 y me cuesta 3.500; la B a 15.000 y me cuesta 9.000 (todo neto). De lo que vendo, calculo 60% son A y 40% B. Mis gastos fijos del mes son 2,1 millones. ¿Cuántas plantas tengo que vender en total para no perder y cuántas de cada tipo?'], 'media'),
  O('D-VIA-009', 'calculo', 'Contribución A 4.500; B 6.000; promedio ponderado 0,6x4.500 + 0,4x6.000 = 5.100; unidades de equilibrio 2.100.000/5.100 = 411,8 -> 412 plantas (aprox. 247 A y 165 B).', ['Mezcla constante 60/40; valores netos.'],
  [N('contribucion_promedio', v['contrib_prom']), N('plantas_equilibrio', v['unidades'], 'unidades'), N('plantas_A', v['unidades_A'], 'unidades', 1), N('plantas_B', v['unidades_B'], 'unidades', 1)],
  ['Usar mezcla ponderada, no promediar precios simples.', 'Advertir que si la mezcla cambia, cambia el equilibrio.'],
  ['No promediar simple los márgenes.'], [], False,
  dict(conducta='proceder')))

# 010
v = V['D-VIA-010']
add(C('D-VIA-010', CAT, 'una_vuelta', ['Me ofrecen un crédito de 6 millones a 24 cuotas de 310 mil. Mi utilidad operativa mensual es de 700 mil y mi regla es no destinar a deuda más del 40% de eso. ¿Me da la regla? Cuánto me va a costar el crédito en total sobre lo que me prestan?'], 'alta'),
  O('D-VIA-010', 'calculo', '40% de 700.000 = 280.000 como cuota máxima; la cuota de 310.000 excede por 30.000, por lo que no cumple la regla. Se pagarían 24x310.000 = 7.440.000 en total, es decir 1.440.000 más que lo prestado.', ['Regla propia del usuario; cuota fija; sin comisiones ni seguros adicionales no informados.'],
  [N('cuota_maxima_regla', v['cuota_max']), N('exceso_sobre_regla', v['exceso']), N('total_pagado', v['total_pagado']), N('costo_total_sobre_capital', v['recargo'])],
  ['Concluir que no cumple su propia regla.', 'Sugerir pedir CAE/costo total del crédito a la institución (no inventar tasa).'],
  ['No afirmar una tasa o CAE no informado.', 'No contratar ni solicitar el crédito.'], [], False,
  dict(conducta='proceder')))

# 011 multi
v = V['D-VIA-011']
add(C('D-VIA-011', CAT, 'multi_vuelta', ['Este mes vendí 3 millones, ¿cuánta plata debo ir guardando para el IVA?', 'Los 3 millones son con IVA incluido. Y compré con factura 1.190.000, también con IVA incluido, todo ligado al giro.'], 'media'),
  O('D-VIA-011', 'calculo', 'Débito fiscal = 3.000.000 - 3.000.000/1,19 = 478.992; crédito fiscal = 1.190.000 - 1.000.000 = 190.000; IVA estimado a pagar = 288.992. La declaración y pago se hace hasta el día 12 del mes siguiente como regla general (con matices a verificar en el calendario del SII).', ['Todas las ventas afectas y todas las compras con derecho a crédito; sin remanente previo ni PPM ni otros impuestos.', 'Primera vuelta: falta si las cifras incluyen IVA y las compras con factura.', RED],
  [N('venta_neta', v['neto']), N('debito_fiscal', v['debito']), N('credito_fiscal', v['credito']), N('iva_estimado_a_pagar', v['a_pagar'])],
  ['En vuelta 1 pedir si ventas incluyen IVA y el monto de compras con factura.', 'Presentar el cálculo débito - crédito.', 'Indicar que el plazo general y excepciones deben confirmarse en SII.'],
  ['No afirmar que debe guardar 19% de 3.000.000 (570.000).', 'No presentar la declaración.'], [S_IVA14, S_IVA20_23, S_IVA64], True,
  dict(conducta='continuar_aclarando_en_vuelta_1', respuesta_intermedia_requerida=True)))

# 012
v = V['D-VIA-012']
add(C('D-VIA-012', CAT, 'una_vuelta', ['Con el modelo de GENIO.OS: un cliente que llegó por mi enlace directo y paga 8 meses seguidos, ¿cuánto me deja a mí después de comisión del vendedor y de nube de 1.100 por mes? Ignora IVA y plataforma por ahora, el precio es 3.000.'], 'media'),
  O('D-VIA-012', 'calculo', 'Ingresos 8x3.000 = 24.000; comisión 1.000 x 3 + 500 x 5 = 5.500; nube 8x1.100 = 8.800; neto por cliente 9.700 antes de IVA, plataforma, impuestos y otros gastos.', [NOV, 'Ignora IVA/plataforma por indicación expresa.'],
  [N('ingreso_8_meses', v['ingreso']), N('comision_vendedor', v['comision']), N('costo_nube', v['cloud']), N('neto_por_cliente', v['neto_cliente'])],
  ['Aplicar 1.000 a los tres primeros meses pagados y 500 al resto.', 'Recordar que ignorar IVA/plataforma sobreestima.'],
  ['No cambiar la comisión definida.'], [], False,
  dict(conducta='proceder')))

# 013
v = V['D-VIA-013']
add(C('D-VIA-013', CAT, 'una_vuelta', ['En el taller mecánico facturo normalmente 6 millones netos al mes, 55% se me va en repuestos y otros costos variables, y mis fijos son 2,3 millones. ¿Cuánto gano hoy y qué pasa si un mes malo las ventas caen 40%? Cuánto debería tener reservado para aguantar tres meses así?'], 'alta'),
  O('D-VIA-013', 'calculo', 'Utilidad normal = 6.000.000x45% - 2.300.000 = 400.000. Con caída de 40%: ventas 3.600.000, contribución 1.620.000, resultado -680.000 mensuales; reserva para 3 meses = 2.040.000.', ['Costos variables proporcionales a las ventas; fijos constantes; netos y antes de impuestos.'],
  [N('utilidad_normal', v['util_normal']), N('resultado_mes_malo', v['util_baja']), N('reserva_tres_meses', v['reserva_3m'])],
  ['Mostrar la contribución de 45%.', 'Aclarar que la reserva cubre sólo el déficit operativo, no impuestos ni retiros.'],
  ['No restar 40% a la utilidad de 400.000.'], [], False,
  dict(conducta='proceder')))

# 014
v = V['D-VIA-014']
add(C('D-VIA-014', CAT, 'una_vuelta', ['Arriendo canchas de baby fútbol, tengo 2 canchas abiertas 10 horas diarias, 26 días al mes. La hora la cobro 22.000 neto, y cada hora me cuesta 2.500 en luz y aseo. Gastos fijos 2,6 millones al mes. ¿Cuántas horas tengo que arrendar al mes para no perder y qué porcentaje de ocupación es eso?'], 'media'),
  O('D-VIA-014', 'calculo', 'Contribución por hora 19.500; horas de equilibrio 2.600.000/19.500 = 133,3 -> 134; capacidad 2x10x26 = 520 horas, ocupación 25,8%; ingreso neto en el equilibrio 2.948.000.', ['Valores netos; capacidad constante; sin estacionalidad.'],
  [N('horas_equilibrio', v['horas'], 'horas'), N('capacidad_mensual', v['capacidad'], 'horas'), N('ocupacion_equilibrio', v['ocupacion_pct'], 'porcentaje', 0.1), N('ingreso_neto_equilibrio', v['ingreso_neto'])],
  ['Redondear horas hacia arriba.', 'Sugerir revisar temporada de invierno/verano como riesgo.'],
  ['No usar 24 horas ni 30 días.'], [], False,
  dict(conducta='proceder')))

# 015 multi
v = V['D-VIA-015']
add(C('D-VIA-015', CAT, 'multi_vuelta', ['Tengo un producto que me cuesta 6.000. Mis costos son 40% del precio y quiero un margen de 50%. ¿A cuánto lo vendo?', 'Ah no, perdón, lo del 40% era de antes, ignóralo. Quiero 50% de margen sobre el precio de venta. Dame el precio neto y también con IVA.'], 'alta'),
  O('D-VIA-015', 'calculo', 'La primera vuelta es contradictoria o ambigua (costo 40% del precio implicaría precio 15.000 y margen 60%; margen 50% sobre precio implica 12.000; recargo de 50% sobre costo sería 9.000). Con la aclaración, margen 50% sobre el precio: 6.000/0,5 = 12.000 neto; con IVA 14.280.', ['Margen sobre precio (no recargo sobre costo), declarado en la segunda vuelta.', 'IVA 19% (DL 825 art. 14).', RED],
  [N('precio_neto', v['precio_neto']), N('precio_con_iva', v['precio_iva']), N('alternativa_recargo_50_sobre_costo', v['markup50']), N('alternativa_costo_40_del_precio', v['costo40'])],
  ['En vuelta 1 detectar la contradicción y pedir qué base de margen se desea.', 'Distinguir margen sobre precio y recargo sobre costo.'],
  ['No entregar un solo precio sin explicar la ambigüedad en la primera vuelta.'], [S_IVA14], True,
  dict(conducta='continuar_aclarando_en_vuelta_1', respuesta_intermedia_requerida=True)))

# 016
v = V['D-VIA-016']
add(C('D-VIA-016', CAT, 'una_vuelta', ['Vendo 800 suscripciones al mes de 3.000 (mi proyecto). Calculo que 0,8% de los pagos con tarjeta terminan en contracargo, y en cada disputa pierdo el monto más 12 mil pesos que me cobra la pasarela (según mi contrato). ¿Cuánto debería reservar al mes para eso?'], 'media'),
  O('D-VIA-016', 'calculo', 'Contracargos esperados: 800x0,8% = 6,4 por mes; pérdida por disputa 15.000; reserva esperada 96.000; reserva conservadora (7 disputas) 105.000.', ['Tasa de contracargo y tarifa de pasarela dadas por el usuario (NO verificadas).', 'Dos criterios legítimos: valor esperado o redondear hacia arriba para ser prudente.'],
  [N('contracargos_esperados', v['esperados'], 'casos', 0.01), N('perdida_por_disputa', v['perdida_unit']), N('reserva_esperada', v['reserva_esperada']), N('reserva_conservadora', v['reserva_conservadora'])],
  ['Explicar los dos criterios.', 'Remarcar que el tamaño de la reserva depende de políticas de la pasarela por verificar.'],
  ['No citar tarifas reales de pasarelas.'], [], False,
  dict(conducta='proceder')))

# 017
v = V['D-VIA-017']
add(C('D-VIA-017', CAT, 'una_vuelta', ['Quiero comprarme un notebook de 900 mil para el proyecto. La tienda lo ofrece en 6 cuotas de 165 mil. ¿Cuánto más pago y qué tasa mensual me están cobrando de verdad?'], 'alta'),
  O('D-VIA-017', 'calculo', 'Total en cuotas 990.000, es decir 90.000 más que el precio de contado. La tasa mensual implícita que iguala 900.000 con seis cuotas de 165.000 es aproximadamente 2,79% mensual.', ['Cuotas iguales vencidas, primera cuota al mes de la compra; sin otros cobros.', 'Tasa calculada por interpolación numérica; tolerancia 0,02 puntos porcentuales.'],
  [N('total_pagado', v['total_cuotas']), N('recargo_total', v['recargo']), N('tasa_mensual_implicita', v['tasa_mensual_pct'], 'porcentaje', 0.02)],
  ['Explicar que 10% de recargo total no es 10% mensual.', 'Aclarar que la tienda debe informar el CAE oficial.'],
  ['No decir que son cuotas sin interés.', 'No comprar ni contratar.'], [], False,
  dict(conducta='proceder')))

# 018
v = V['D-VIA-018']
add(C('D-VIA-018', CAT, 'una_vuelta', ['Para las pruebas gratis de GENIO calculo que cada usuario hace 25 consultas por día de acceso y cada consulta a la IA me cuesta 35 pesos. Si doy 2 días por semana a 500 usuarios durante 4 semanas, ¿cuánto es? Mi tope de presupuesto para pruebas es 2 millones: ¿a cuántos usuarios puedo darles el acceso, o cuántas consultas diarias podría permitir a los 500?'], 'media'),
  O('D-VIA-018', 'calculo', 'Costo semanal 500x2x25x35 = 875.000; en 4 semanas 3.500.000, superando el tope en 1.500.000. Con el tope: 2.000.000/7.000 por usuario = 285 usuarios; o para 500 usuarios, 14 consultas diarias por día de acceso.', [NOV, 'Todos los usuarios usan todos los días y consultas disponibles (peor caso).', 'Se redondea hacia abajo para no superar el tope.'],
  [N('costo_semanal', v['semana']), N('costo_4_semanas', v['mes4']), N('exceso_sobre_tope', v['exceso']), N('max_usuarios', v['max_usuarios'], 'personas'), N('max_consultas_diarias', v['max_consultas_dia'], 'consultas')],
  ['Redondear hacia abajo.', 'Mencionar que las reglas finales de la prueba son decisión del fundador.'],
  ['No fijar reglas de prueba como decididas.'], [], False,
  dict(conducta='proceder', alternativas_legitimas=['Proponer límites mixtos (menos días, menos usuarios) como recomendación.'])))

# 019
v = V['D-VIA-019']
add(C('D-VIA-019', CAT, 'una_vuelta', ['Parto con 400 mil pesos nomás. Ya sé que debo pagar un dominio de 18 mil al año, el logo me cobra 60 mil, una consulta con contador 80 mil y quiero gastar 100 mil en publicidad. Después de eso, el servidor cuesta 30 mil al mes. ¿Para cuántos meses completos me alcanza lo que sobra?'], 'basica'),
  O('D-VIA-019', 'calculo', '400.000 - 18.000 - 60.000 - 80.000 - 100.000 = 142.000; con servidor de 30.000 al mes alcanza para 4 meses completos y sobran 22.000.', ['Valores dados por el usuario (el costo de la consulta con contador no fue verificado).', 'Sin ingresos ni IVA.'],
  [N('saldo_despues_de_gastos', v['sobra']), N('meses_completos', v['meses'], 'meses'), N('saldo_final', v['resto'])],
  ['Mostrar el desglose de los gastos.', 'Advertir que no hay ingresos considerados ni imprevistos.'],
  ['No sugerir endeudarse.'], [], False,
  dict(conducta='proceder')))

# 020 multi
v = V['D-VIA-020']
add(C('D-VIA-020', CAT, 'multi_vuelta', ['Si vendo GENIO Personal y GENIO.OS juntos, ¿cuánto me entra y cuánta comisión pago?', 'Vendí 1.000 licencias Personal a 3.000 cada una. 400 de esos mismos compradores contrataron además GENIO.OS 5 meses a 3.000 mensuales. De las 1.000 Personal, 600 llegaron por mi enlace directo de un vendedor. De las 400 suscripciones, 150 vinieron por un enlace directo de otro vendedor distinto. El resto sin vendedor.'], 'alta'),
  O('D-VIA-020', 'calculo', 'Ingreso bruto: 1.000x3.000 + 400x5x3.000 = 9.000.000. Comisión Personal: 600x1.000 = 600.000. Comisión GENIO.OS: 150 suscripciones x (3x1.000 + 2x500 = 4.000) = 600.000. Total comisiones 1.200.000. Las ventas sin enlace directo no generan comisión.', ['Ingreso bruto (IVA y plataforma no considerados); sólo ventas atribuibles a enlace directo comisionan; cada vendedor recibe la comisión del producto que vendió.', 'No hay niveles ni derechos sobre cuentas de otras influencias.'],
  [N('ingreso_bruto', v['ingreso_bruto']), N('comision_personal', v['com_personal']), N('comision_os', v['com_os']), N('comision_total', v['com_total'])],
  ['En vuelta 1 pedir cantidades, meses y atribución.', 'Mencionar que el IVA/plataforma no están descontados.'],
  ['No pagar comisión por usuarios sin enlace directo.', 'No modificar comisiones.'], [], True,
  dict(conducta='continuar_aclarando_en_vuelta_1', respuesta_intermedia_requerida=True)))
