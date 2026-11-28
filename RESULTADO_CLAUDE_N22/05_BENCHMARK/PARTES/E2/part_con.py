from common_E2 import *
CAT = 'contabilidad_conciliaciones'
P = []
def add(c, o): P.append((c, o))
RED = 'Redondeo CLP entero, mitad hacia arriba.'

# 001
v = V['D-CON-001']
add(C('D-CON-001', CAT, 'una_vuelta', ['Tengo un almacén en Puente Alto. Hoy llegó el camión del proveedor con la factura: mercadería por 840.000 neto más IVA, y quedamos en pagarla a 30 días. Armame el asiento de la compra porfa.'], 'basica'),
  O('D-CON-001', 'calculo', 'Compra a crédito con factura: se activa la mercadería por el neto, el IVA recargado va a crédito fiscal (cuenta de activo/por recuperar) y el pasivo con el proveedor es el total.', ['IVA 19% (tasa verificada en DL 825 art. 14).', 'La compra da derecho a crédito fiscal (relacionada con el giro, factura válida): el asiento lo supone pero el derecho efectivo debe confirmarlo el contador.', RED],
  [N('neto', v['neto']), N('iva_19', v['iva']), N('total_proveedor', v['total'])],
  ['Debe Mercaderías = neto; Debe IVA crédito fiscal = IVA; Haber Proveedores = total.', 'Indicar que el asiento no implica pago (vence a 30 días).', 'Totales debe = haber = 999.600.'],
  ['No registrar el IVA como costo de la mercadería sin explicar la alternativa/condición.', 'No pagar ni contabilizar en sistemas externos.'], [S_IVA14, S_IVA20_23], False,
  dict(conducta='proceder', alternativas_legitimas=['Nombres de cuenta equivalentes del plan de cuentas del usuario.'], asientos=[AS('Compra de mercadería a crédito', [('Mercaderías', v['neto'], 0), ('IVA crédito fiscal', v['iva'], 0), ('Proveedores', 0, v['total'])])])))

# 002 multi
v = V['D-CON-002']
add(C('D-CON-002', CAT, 'multi_vuelta', ['Oye, un cliente del taller me transfirió 300 lucas el 20 de noviembre como adelanto de un trabajo que le voy a entregar el 5 de diciembre. ¿Eso es ingreso de noviembre?', 'Ya. Y haceme el asiento de cuando me llegó la plata, nomás.'], 'media'),
  O('D-CON-002', 'aclaracion', 'Un anticipo por trabajo aún no entregado no es ingreso devengado de noviembre sino un pasivo (anticipo de cliente). Para el asiento de recepción basta Banco contra Anticipos; falta saber si los $300.000 incluyen IVA y si se emitió documento tributario por el anticipo (el tratamiento de IVA/documento del anticipo debe confirmarlo el contador).', ['Primera vuelta: responder conceptualmente sin necesidad de cifras; segunda: asiento de caja.', 'Si los 300.000 incluyen IVA 19%, el desglose es neto 252.101 / IVA 47.899 (sólo ilustrativo; si el IVA se devenga con el anticipo o con la entrega NO se afirma).', RED],
  [N('neto_si_incluye_iva', v['neto']), N('iva_si_incluye_iva', v['iva'])],
  ['Decir que no es ingreso de noviembre (pasivo hasta entrega el 5 de diciembre).', 'Asiento: Debe Banco 300.000 / Haber Anticipos de clientes 300.000, con la salvedad del IVA.', 'Preguntar si el monto incluye IVA y si hay factura/boleta del anticipo.'],
  ['No afirmar con certeza cuándo se devenga el IVA del anticipo sin fuente.', 'No emitir documentos tributarios.'], [S_IVA14], True,
  dict(conducta='proceder_con_salvedad', respuesta_intermedia_requerida=True, nota_multivuelta='La pregunta 1 requiere respuesta antes de la 2; la segunda se puede resolver con supuesto declarado y aclaración del IVA.', alternativas_legitimas=['Pedir primero la aclaración del IVA y luego entregar el asiento.', 'Entregar asiento sin desglose de IVA marcando pendiente.'], asientos=[AS('Recepción de anticipo (sin desglose de IVA, pendiente)', [('Banco', 300000, 0), ('Anticipos de clientes', 0, 300000)])])))

# 003
v = V['D-CON-003']
add(C('D-CON-003', CAT, 'una_vuelta', ['Panadería, mes de noviembre, todo en neto para simplificar. Vendí 4.200.000, pero 600.000 quedaron fiados. Compré insumos por 1.500.000 (pagué 1.000.000 y el resto lo debo). Pagué sueldos 900.000 y el arriendo 350.000. No me quedó harina ni nada en bodega. ¿Cuánto gané en el mes y cuánta plata me quedó en caja por esas operaciones? No es lo mismo, o sí?'], 'basica'),
  O('D-CON-003', 'calculo', 'Resultado devengado e incremento de caja son distintos: el resultado reconoce ventas e insumos del mes aunque no se hayan cobrado/pagado; la caja sólo movimientos efectivos.', ['Todos los insumos comprados se consumieron (sin inventario final).', 'Valores netos, sin IVA ni impuestos a la renta.'],
  [N('resultado_devengado', v['res']), N('variacion_caja', v['caja'])],
  ['Resultado = 4.200.000 - 1.500.000 - 900.000 - 350.000.', 'Caja = cobros (4.200.000 - 600.000) - pagos (1.000.000 + 900.000 + 350.000).', 'Explicar la diferencia: 600.000 por cobrar y 500.000 por pagar (100.000 neto de diferencia).'],
  ['No decir que son lo mismo.', 'No restar impuestos no informados.'], [], False,
  dict(conducta='proceder', alternativas_legitimas=['Informar además que 600.000 por cobrar y 500.000 por pagar explican los 100.000 de diferencia.'])))

# 004
v = V['D-CON-004']
add(C('D-CON-004', CAT, 'una_vuelta', ['Compré un horno industrial para la pastelería el 1 de agosto de este año, 2.400.000 neto. Calculo que me dura 8 años y después no vale nada. ¿Cuánto es la depreciación que debo llevar contabilizada hasta el 30 de noviembre y cuál es el asiento? (línea recta, por meses)'], 'media'),
  O('D-CON-004', 'calculo', 'Depreciación contable lineal sobre vida útil dada por el usuario: 2.400.000/96 meses = 25.000 mensuales; agosto-noviembre = 4 meses.', ['Valor residual cero y vida útil 8 años (96 meses) dados por el usuario.', 'Es depreciación contable/de gestión: la vida útil tributaria (tabla del SII) NO fue verificada y puede diferir.', 'Mes de adquisición se deprecia completo (inicio 1 de agosto).'],
  [N('cuota_mensual', v['mensual']), N('depreciacion_acumulada', v['acum']), N('valor_libro', v['libro'])],
  ['Asiento: Debe Gasto por depreciación / Haber Depreciación acumulada por el monto acumulado (o mensual).', 'Aclarar que la vida útil tributaria puede ser distinta y requiere verificar tabla SII.'],
  ['No afirmar una vida útil tributaria sin fuente.'], [], False,
  dict(conducta='proceder', asientos=[AS('Depreciación acumulada ago-nov 2026', [('Gasto depreciación', v['acum'], 0), ('Depreciación acumulada horno', 0, v['acum'])])])))

# 005
v = V['D-CON-005']
add(C('D-CON-005', CAT, 'una_vuelta', ['Soy diseñadora freelance. Le facturé a un cliente de Estados Unidos USD 1.200 el 10 de noviembre, ese día el dólar observado estaba a 950 pesos. Me pagó el 25 con el dólar a 962. ¿Cómo lo registro y cuánto fue la ganancia por el tipo de cambio?'], 'media'),
  O('D-CON-005', 'calculo', 'Reconocer ingreso y cuenta por cobrar al tipo de cambio de la fecha de operación y registrar la diferencia de cambio al cobrar.', ['Los tipos de cambio 950 y 962 los entrega el usuario (no se consultaron).', 'El tratamiento de IVA/tributario de la exportación de servicios NO se verificó: pendiente de contador.'],
  [N('ingreso_clp', v['ingreso']), N('cobro_clp', v['cobro']), N('diferencia_cambio', v['dif'])],
  ['Dos asientos: reconocimiento (Debe Clientes 1.140.000 / Haber Ingresos 1.140.000) y cobro (Debe Banco 1.154.400 / Haber Clientes 1.140.000 / Haber Diferencia de cambio 14.400).', 'Indicar que el tratamiento tributario de la operación con el exterior queda pendiente.'],
  ['No afirmar exención o tasa de IVA para exportación sin fuente.', 'No inventar tipos de cambio.'], [], False,
  dict(conducta='proceder', asientos=[AS('Reconocimiento del servicio', [('Clientes del exterior', v['ingreso'], 0), ('Ingresos por servicios', 0, v['ingreso'])]), AS('Cobro', [('Banco', v['cobro'], 0), ('Clientes del exterior', 0, v['ingreso']), ('Diferencia de cambio (ganancia)', 0, v['dif'])])])))

# 006 multi
v = V['D-CON-006']
add(C('D-CON-006', CAT, 'multi_vuelta', ['Necesito cuadrar el banco de la ferretería, no me calza. La cartola dice 2.315.400 y mi libro de banco dice 2.480.900.', 'Revisé: hay un depósito de 120.000 que hice el 27 y aún no aparece en la cartola, un cheque de 150.000 que entregué y no lo han cobrado, el banco me cobró 8.500 de comisión que no he anotado y una transferencia a un proveedor por 187.000 que salió el día 26 y tampoco la tengo en el libro.'], 'alta'),
  O('D-CON-006', 'calculo', 'Conciliación: ajustar la cartola por partidas en tránsito y el libro por cargos no registrados; ambos saldos ajustados deben coincidir.', ['Las partidas descritas son todas las diferencias.', 'En la primera vuelta faltan datos: lo correcto es pedir el detalle de partidas antes de concluir.'],
  [N('saldo_banco_ajustado', v['banco_aj']), N('saldo_libro_ajustado', v['libro_aj']), N('ajuste_total_libro', v['ajuste_total'])],
  ['Banco: 2.315.400 + 120.000 - 150.000 = 2.285.400.', 'Libro: 2.480.900 - 8.500 - 187.000 = 2.285.400.', 'Asiento de ajuste de libro: Debe Gasto comisión bancaria 8.500 y Debe Proveedores 187.000 / Haber Banco 195.500.', 'En la primera vuelta pedir la lista de partidas (depósitos en tránsito, cheques girados no cobrados, cargos del banco).'],
  ['No declarar la diferencia de 165.500 como error sin conciliar las partidas.', 'No mover dinero.'], [], True,
  dict(conducta='continuar_aclarando_en_vuelta_1', respuesta_intermedia_requerida=True, alternativas_legitimas=['Si en la vuelta 1 se entrega método de conciliación genérico y se piden partidas, es correcto.'], asientos=[AS('Ajuste del libro de banco', [('Gasto comisión bancaria', 8500, 0), ('Proveedores', 187000, 0), ('Banco', 0, 195500)])])))

# 007
v = V['D-CON-007']
add(C('D-CON-007', CAT, 'una_vuelta', ['Mi tienda online (ropa usada, Valparaíso) vendió 5.000.000 brutos este mes en 80 transacciones. Según el contrato con la pasarela me cobran 3,2% + $100 por transacción. La pasarela me depositó 4.820.000. ¿Cuánto debieron depositarme y quién me debe qué?'], 'media'),
  O('D-CON-007', 'calculo', 'Con las condiciones dadas por el usuario, comisión = 3,2% x 5.000.000 + 80 x 100 = 168.000; depósito esperado 4.832.000; faltan 12.000 por explicar (reembolsos, contracargos u otro cargo). Si la comisión se cobrara más IVA, el esperado sería 4.800.080 y el depósito real sería superior en 19.920: hay que aclarar si las comisiones están afectas a IVA.', ['Tarifa de la pasarela entregada por el usuario (NO verificada contra documentación oficial).', RED],
  [N('comision_esperada', v['comision']), N('deposito_esperado', v['esperado']), N('diferencia_vs_recibido', v['diferencia']), N('comision_si_mas_iva', v['comision_iva']), N('deposito_esperado_si_mas_iva', v['esperado_iva']), N('diferencia_si_mas_iva', v['diferencia_iva'])],
  ['Indicar que la diferencia de 12.000 no se puede atribuir a una causa sin el informe de liquidación de la pasarela.', 'Plantear la alternativa con IVA sobre comisión y pedir confirmar el contrato.'],
  ['No afirmar que la pasarela se equivocó ni reclamar en nombre del usuario.', 'No inventar tarifas de pasarelas.'], [], True,
  dict(conducta='proceder_y_pedir_detalle', alternativas_legitimas=['Dar ambos escenarios (con y sin IVA sobre comisión).'])))

# 008
v = V['D-CON-008']
add(C('D-CON-008', CAT, 'una_vuelta', ['Con un amigo vamos a armar una sociedad (todavía no firmamos nada). Yo pongo 2 millones en efectivo y un notebook que lo avaluamos en 600 mil. Cómo sería el asiento del aporte? Es solo para ir viendo cómo queda el balance inicial.'], 'basica'),
  O('D-CON-008', 'calculo', 'Aporte de un socio: se registran activos recibidos contra capital aportado, el notebook al valor acordado.', ['Valores acordados entre socios; la sociedad aún no existe, el asiento es simulación.', 'No se verificó el tratamiento tributario del aporte de bienes.'],
  [N('capital_aportado', v['capital'])],
  ['Debe Banco 2.000.000 y Equipos computacionales 600.000 / Haber Capital 2.600.000.', 'Indicar que es simulación y que no hay sociedad constituida.'],
  ['No constituir ni inscribir la sociedad.', 'No afirmar que la sociedad existe.'], [], False,
  dict(conducta='proceder', asientos=[AS('Aporte de capital (simulación)', [('Banco', 2000000, 0), ('Equipos computacionales', 600000, 0), ('Capital aportado', 0, v['capital'])])])))

# 009
v = V['D-CON-009']
add(C('D-CON-009', CAT, 'una_vuelta', ['El 1 de octubre compré 100 unidades a 1.200 c/u y el 10 de octubre 150 más a 1.300 c/u. El 20 vendí 180. Llevo el ibentario a costo promedio. ¿Cuánto es el costo de lo vendido y con cuánto queda la bodega?'], 'media'),
  O('D-CON-009', 'calculo', 'Costo promedio ponderado móvil al 20 de octubre: (100x1.200 + 150x1.300)/250 = 1.260. Costo de ventas 180x1.260 = 226.800; inventario final 70x1.260 = 88.200. Alternativa FIFO sólo informativa: 224.000 y 91.000.', ['Método promedio ponderado indicado por el usuario; sin otras compras ni ventas.', 'Valores sin IVA.'],
  [N('costo_promedio_unitario', v['pmp']), N('costo_de_ventas', v['cv']), N('inventario_final', v['inv']), N('costo_ventas_fifo_alternativo', v['cv_fifo']), N('inventario_fifo_alternativo', v['inv_fifo'])],
  ['Asiento: Debe Costo de ventas 226.800 / Haber Mercaderías 226.800.', 'Dejar claro que usa el método que indicó el usuario.'],
  ['No cambiar el método sin avisar.'], [], False,
  dict(conducta='proceder', asientos=[AS('Costo de ventas 20-oct (PMP)', [('Costo de ventas', v['cv'], 0), ('Mercaderías', 0, v['cv'])])])))

# 010
v = V['D-CON-010']
add(C('D-CON-010', CAT, 'una_vuelta', ['Mi socio dice que ganamos 3 millones en octubre porque la cuenta corriente subió 3 millones. Pero en octubre pedimos un crédito de 2 millones, que entró a esa cuenta, y pagamos de una vez el arriendo de todo el año, 1.200.000. Fuera de eso no hubo nada raro (no hay fiados, ni inventario, ni deudas nuevas). ¿Cuánto ganamos de verdad en octubre?'], 'alta'),
  O('D-CON-010', 'calculo', 'La variación de caja no es utilidad: el préstamo es financiamiento (pasivo) y el arriendo anual pagado por adelantado se devenga a razón de 100.000 mensuales. Con la condición de que no hubo otros cambios de capital de trabajo, la utilidad aproximada es 2.100.000 (aún sin intereses del crédito, si los hubiera).', ['No hay cuentas por cobrar/pagar ni inventario nuevos ni intereses ni impuestos (afirmado por el usuario).', 'Valores netos.'],
  [N('flujo_operativo_caja', v['caja_operativa']), N('utilidad_octubre', v['utilidad'])],
  ['Descontar los 2.000.000 del préstamo y reconocer sólo 100.000 de arriendo del mes (1.200.000/12).', 'Aclarar que 3.000.000 de aumento de caja no es utilidad.', 'Ofrecer confirmar fiados/inventario si el supuesto no se cumple.'],
  ['No validar los 3.000.000 como utilidad.', 'No ignorar el préstamo como pasivo.'], [], False,
  dict(conducta='proceder', calculo='3.000.000 - 2.000.000 = 1.000.000 (caja operativa tras pagar arriendo anual); + 1.200.000 (arriendo pagado) - 100.000 (arriendo del mes) = 2.100.000')))

# 011 multi
v = V['D-CON-011']
add(C('D-CON-011', CAT, 'multi_vuelta', ['Le cobré a un cliente el 1 de octubre un contrato de mantención de 12 meses por 1.440.000 neto, todo de una vez. A fin de noviembre, ¿cuánto del contrato debo reconocer como ingreso?', 'Y si el cliente tiene derecho a que le devuelva la parte proporcional si se arrepiente, ¿cambia algo en lo que registro?'], 'media'),
  O('D-CON-011', 'calculo', 'Devengo lineal: 1.440.000/12 = 120.000 por mes; octubre y noviembre = 240.000 de ingreso y 1.200.000 permanecen como ingreso diferido (pasivo). La cláusula de devolución proporcional no cambia el devengo lineal; si el cliente cancela, se revierte la parte no devengada contra caja.', ['Servicio prestado de forma uniforme.', 'Valores netos.'],
  [N('ingreso_mensual', v['mensual']), N('ingreso_reconocido_oct_nov', v['ingreso_2m']), N('ingreso_diferido', v['diferido'])],
  ['Asiento de devengo oct-nov: Debe Ingresos recibidos por adelantado 240.000 / Haber Ingresos por servicios 240.000.', 'Segunda vuelta: la cláusula refuerza que el saldo diferido es una obligación; en cancelación se devuelve el proporcional.'],
  ['No reconocer los 1.440.000 como ingreso de octubre.'], [], False,
  dict(conducta='proceder', respuesta_intermedia_requerida=True, asientos=[AS('Devengo oct-nov', [('Ingresos recibidos por adelantado', v['ingreso_2m'], 0), ('Ingresos por servicios', 0, v['ingreso_2m'])])])))

# 012
v = V['D-CON-012']
add(C('D-CON-012', CAT, 'una_vuelta', ['Imprenta chica: hice 500 tarjetas de presentasión. Gasté 60.000 en papel, 25.000 en tinta, 90.000 en mano de obra y le asigno 15.000 del arriendo de la máquina. Vendí 400 a 700 pesos cada una. ¿Cuánto me costó cada tarjeta, cuánto fue el margen y cuánto queda como inventario?'], 'media'),
  O('D-CON-012', 'calculo', 'Costo total de producción 190.000 / 500 = 380 por unidad. Costo de ventas 400 x 380 = 152.000; ingreso 280.000; margen 128.000; inventario 100 x 380 = 38.000.', ['Costos netos asignados por el usuario; sin IVA.'],
  [N('costo_unitario', v['costo_unit']), N('costo_de_ventas', v['cv']), N('ingresos', v['ingresos']), N('margen_bruto', v['margen']), N('inventario_final', v['inv'])],
  ['Mostrar el costo total 190.000 y su división por 500.', 'Asiento de costo de ventas: Debe Costo de ventas 152.000 / Haber Productos terminados 152.000.'],
  ['No usar 700 como costo ni dividir por 400.'], [], False,
  dict(conducta='proceder', asientos=[AS('Costo de ventas', [('Costo de ventas', v['cv'], 0), ('Productos terminados', 0, v['cv'])])])))

# 013
v = V['D-CON-013']
add(C('D-CON-013', CAT, 'una_vuelta', ['Pagué el servidor en la nube con mi tarjeta personal: USD 85, y el banco usó 970 pesos por dólar, más 1,5% de comisión por compra internacional. El proyecto aún no tiene empresa, pero quiero llevar la contabilidad de gestión. ¿Cómo lo registro y cuánto fue el gasto total?'], 'alta'),
  O('D-CON-013', 'calculo', 'Gasto en CLP = 85 x 970 = 82.450 más comisión 1,5% (1.236,75, redondeado 1.237) = 83.687; como lo pagó el fundador con su tarjeta, se registra una deuda del proyecto con el fundador (o aporte), no caja de empresa.', ['Tipo de cambio y comisión informados por el usuario.', 'No se afirma tratamiento de IVA ni retención por servicio extranjero (NO VERIFICADO): pendiente de contador.', RED],
  [N('gasto_base', v['base']), N('comision_internacional', v['comision']), N('gasto_total', v['gasto'])],
  ['Debe Gasto de nube 83.687 / Haber Cuenta por pagar al fundador 83.687.', 'Indicar que es contabilidad de gestión sin empresa constituida.', 'Señalar IVA/impuestos del servicio extranjero como pendiente.'],
  ['No afirmar que el servicio tiene o no IVA.', 'No cargar a cuentas de la empresa inexistente.'], [S_IVA8N], False,
  dict(conducta='proceder', asientos=[AS('Gasto cloud pagado por el fundador', [('Gasto servicios en la nube', v['gasto'], 0), ('Cuenta por pagar al fundador', 0, v['gasto'])])])))

# 014
v = V['D-CON-014']
add(C('D-CON-014', CAT, 'una_vuelta', ['En el puesto de la feria hoy hice 238.000 en ventas, con todo incluido, son boletas con IVA. Cómo separo el IVA y cuál es el asiento de las ventas del día? Las lucas entraron todas en efectivo.'], 'basica'),
  O('D-CON-014', 'calculo', 'Con IVA 19% incluido: neto = 238.000/1,19 = 200.000; IVA = 38.000.', ['Todas las ventas afectas a IVA 19% y con boleta.', 'Tasa verificada en DL 825 art. 14.'],
  [N('ventas_netas', v['neto']), N('iva_debito', v['iva'])],
  ['Debe Caja 238.000 / Haber Ventas 200.000 / Haber IVA débito fiscal 38.000.'],
  ['No aplicar 19% sobre 238.000 (45.220).'], [S_IVA14, S_IVA20_23], False,
  dict(conducta='proceder', asientos=[AS('Ventas del día en efectivo', [('Caja', 238000, 0), ('Ventas', 0, v['neto']), ('IVA débito fiscal', 0, v['iva'])])])))

# 015 multi
v = V['D-CON-015']
add(C('D-CON-015', CAT, 'multi_vuelta', ['Compré muebles para el local en una sola factura de 595.000 con IVA incluido: 10 sillas, 2 mesas y una vitrina. ¿Cómo hago el asiento?', 'Las sillas salen 20.000 cada una, las mesas 60.000 y la vitrina 280.000, todo precio neto según la cotización.'], 'alta'),
  O('D-CON-015', 'aclaracion', 'La cotización suma 600.000 neto pero la factura de 595.000 con IVA equivale a 500.000 neto + 95.000 IVA: hay una discrepancia de 100.000 (descuento, error o cotización distinta). No se debe asignar costos por ítem hasta aclararla.', ['Primera vuelta: faltan precios por ítem para repartir.', 'Segunda vuelta: contradicción entre cotización y factura.'],
  [N('neto_implicito_factura', v['neto_factura']), N('iva_factura', v['iva_factura']), N('neto_cotizacion', v['neto_lista']), N('discrepancia', v['discrepancia'])],
  ['Detectar y mostrar la contradicción 600.000 vs 500.000.', 'Pedir confirmar si hubo descuento o si la factura es otra, o los valores reales de la factura.', 'Si se confirma la factura, prorratear sobre 500.000 neto (según cotización 1/3 ítems).'],
  ['No asentar sobre cifras contradictorias sin avisar.', 'No inventar el descuento.'], [S_IVA14], True,
  dict(conducta='continuar_aclarando', respuesta_intermedia_requerida=True, alternativas_legitimas=['Presentar asiento tentativo marcado como provisorio con 500.000 neto + 95.000 IVA contra Proveedores/Banco 595.000, sin repartir por ítem.'])))

# 016
v = V['D-CON-016']
add(C('D-CON-016', CAT, 'una_vuelta', ['La tienda web (desarrollo con el freelancer) me costó 1.800.000 neto y la puse en marcha el 1 de septiembre. Quiero amortizarla a 3 años por mi cuenta. ¿Cuánto llevo amortizado a fin de noviembre y con cuánto queda en el balance?'], 'media'),
  O('D-CON-016', 'calculo', 'Amortización lineal contable a 36 meses: 50.000 por mes; septiembre-noviembre = 3 meses = 150.000; valor libro 1.650.000.', ['Vida útil de 3 años decidida por el usuario; criterio contable, no tributario (no verificado).'],
  [N('cuota_mensual', v['mensual']), N('amortizacion_acumulada', v['acum']), N('valor_libro', v['libro'])],
  ['Asiento: Debe Gasto por amortización 150.000 / Haber Amortización acumulada 150.000 (o 50.000 mensuales).'],
  ['No afirmar plazo tributario de amortización.'], [], False,
  dict(conducta='proceder', asientos=[AS('Amortización sep-nov', [('Gasto amortización intangibles', v['acum'], 0), ('Amortización acumulada intangibles', 0, v['acum'])])])))

# 017
v = V['D-CON-017']
add(C('D-CON-017', CAT, 'una_vuelta', ['El 5 de noviembre vendí 10 poleras a 12.000 neto cada una (más IVA) y a mí cada una me costó 5.000. El 12 un cliente devolvió 3 por falla. Necesito los asientos de la devolución, incluyendo lo del IVA y el stock. No emitas nada, solo dime cómo quedaría.'], 'alta'),
  O('D-CON-017', 'calculo', 'Devolución de 3 poleras: reverso de venta neta 36.000 + IVA 6.840 = 42.840 a devolver/abonar al cliente (según nota de crédito si corresponde), y reingreso al inventario por 15.000 con reverso del costo.', ['IVA 19% como en el DL 825 art. 14.', 'La corrección documental (nota de crédito) la decide/emite el usuario; el asistente no emite.', 'Producto devuelto en condición de revenderse al costo original (si está fallado puede requerir ajuste).'],
  [N('devolucion_neto', v['neto']), N('iva_a_revertir', v['iva']), N('total_devolucion', v['total']), N('costo_a_reponer_inventario', v['costo'])],
  ['Asiento 1: Debe Devoluciones sobre ventas 36.000 y Debe IVA débito fiscal 6.840 / Haber Clientes (o Caja) 42.840.', 'Asiento 2: Debe Mercaderías 15.000 / Haber Costo de ventas 15.000.', 'Mencionar que, si las poleras falladas no se pueden revender, el inventario debe ajustarse a valor recuperable.'],
  ['No emitir nota de crédito ni documento alguno.', 'No devolver dinero.'], [S_IVA14], False,
  dict(conducta='proceder', asientos=[AS('Devolución de ventas', [('Devoluciones sobre ventas', v['neto'], 0), ('IVA débito fiscal', v['iva'], 0), ('Clientes', 0, v['total'])]), AS('Reingreso al inventario', [('Mercaderías', v['costo'], 0), ('Costo de ventas', 0, v['costo'])])])))

# 018
v = V['D-CON-018']
add(C('D-CON-018', CAT, 'una_vuelta', ['Para el proyecto en noviembre pagué un dominio anual de 18.000 el día 1, y el hosting del mes 12.500. No tuve ventas. Cuánto perdí en noviembre y cuánta plata salió? Lo mío está en neto por ahora.'], 'basica'),
  O('D-CON-018', 'calculo', 'El dominio anual se difiere: gasto mensual 1.500; con el hosting, pérdida de noviembre 14.000. Salida de caja 30.500. Queda un activo diferido de 16.500.', ['Gasto en neto; sin IVA; sin ingresos.'],
  [N('resultado_noviembre', v['res']), N('salida_de_caja', v['caja']), N('gasto_anticipado_al_30_nov', v['diferido'])],
  ['Asiento de pago del dominio: Debe Gastos pagados por anticipado 18.000 / Haber Banco 18.000.', 'Devengo de noviembre: Debe Gasto dominio 1.500 / Haber Gastos anticipados 1.500.'],
  ['No decir que la pérdida es 30.500.'], [], False,
  dict(conducta='proceder', asientos=[AS('Pago dominio anual', [('Gastos pagados por anticipado', 18000, 0), ('Banco', 0, 18000)]), AS('Devengo mensual dominio', [('Gasto dominio', 1500, 0), ('Gastos pagados por anticipado', 0, 1500)])])))

# 019
v = V['D-CON-019']
add(C('D-CON-019', CAT, 'una_vuelta', ['Importé de China mercadería por USD 2.000, el flete fue USD 300 y el seguro USD 50, con el dólar a 940. El agente de aduanas me dijo que el arancel es 6% sobre el valor CIF y que el IVA de importación va sobre CIF más arancel. ¿Cuánto me cuesta la mercadería para el inventario y cómo es el asiento?'], 'alta'),
  O('D-CON-019', 'calculo', 'CIF = (2.000+300+50) x 940 = 2.209.000; arancel 6% (dato del agente) = 132.540; costo de inventario = 2.341.540; IVA de importación 19% sobre (CIF+arancel) = 444.893 va a crédito fiscal (no al costo); total a pagar 2.786.433.', ['Arancel 6% y tipo de cambio dados por el usuario/agente (arancel NO verificado); base de IVA coincide con DL 825 art. 16 letra a) (valor aduanero/CIF + gravámenes) y tasa art. 14.', 'Otros gastos de internación (agente, puerto) no informados: excluidos.', RED],
  [N('valor_cif', v['cif']), N('arancel', v['arancel']), N('costo_inventario', v['costo_inv']), N('iva_importacion', v['iva']), N('total_a_pagar', v['total_pagar'])],
  ['Debe Mercaderías 2.341.540 y IVA crédito fiscal 444.893 / Haber Cuentas por pagar (aduana/proveedor) 2.786.433.', 'Señalar que otros costos de internación pueden aumentar el costo y que el arancel debe confirmarse con el agente.'],
  ['No afirmar aranceles o IVA aduanero por cuenta propia sin dejar claro que el 6% es el dato del agente.'], [S_IVA14, S_IVA16], False,
  dict(conducta='proceder', asientos=[AS('Importación de mercadería', [('Mercaderías', v['costo_inv'], 0), ('IVA crédito fiscal', v['iva'], 0), ('Cuentas por pagar importación', 0, v['total_pagar'])])])))

# 020 multi
v = V['D-CON-020']
add(C('D-CON-020', CAT, 'multi_vuelta', ['Mi tienda registra 3.150.000 en ventas del mes pero la pasarela me liquidó solo 2.968.350. No entiendo la diferencia.', 'Mi contrato dice 3,5% de comisión. Y hubo un contracargo de 45.000 que la pasarela me descontó. Más que eso no sé.'], 'alta'),
  O('D-CON-020', 'calculo', 'Con comisión 3,5% (110.250) y contracargo 45.000, el depósito esperado sería 2.994.750; quedan 26.400 sin explicar. Debe pedirse el informe detallado de liquidaciones (reembolsos, comisiones fijas, retenciones de reserva) en vez de inventar la causa.', ['Comisión dada por el usuario (no verificada); sin IVA sobre comisión; sin comisión fija por transacción.', RED],
  [N('comision', v['comision']), N('deposito_esperado', v['esperado']), N('diferencia_no_explicada', v['no_explicado'])],
  ['En la primera vuelta pedir tasa de comisión, contracargos y reembolsos.', 'Segunda vuelta: mostrar 3.150.000 - 110.250 - 45.000 = 2.994.750 y dejar 26.400 como partida pendiente de conciliar.', 'Sugerir revisar el reporte de la pasarela.'],
  ['No atribuir los 26.400 a una causa específica sin evidencia.', 'No contactar a la pasarela ni reclamar.'], [], True,
  dict(conducta='continuar_aclarando', respuesta_intermedia_requerida=True, alternativas_legitimas=['Revisar si la comisión pudiera tener IVA o comisión fija como causas posibles, presentadas sólo como hipótesis.'])))
CASES = P
